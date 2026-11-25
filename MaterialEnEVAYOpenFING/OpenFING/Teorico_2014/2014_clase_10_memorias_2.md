---
id: "T04_2014_clase_10_memorias_2"
curso: "Arquitectura de Computadoras"
categoria: "por_tema"
tema_codigo: "T04"
tema: "Circuitos secuenciales, flip-flops, contadores y memorias RAM"
tipo: "teorico_2014"
anio: 2014
numero: 10
titulo: "Clase 2014 #10: Memorias II"
duracion: "02:20:10"
fragmentos: 28
subtitulos: 1704
palabras: 12694
fuente_vtt: "OpenFING/Teorico_2014/vtt_originales/2014_clase_10_memorias_2.vtt"
archivo_jsonl: "OpenFING/Teorico_2014/2014_clase_10_memorias_2_fragmentos.jsonl"
---

# Clase 2014 #10: Memorias II (2014)

- **Tema:** T04 — Circuitos secuenciales, flip-flops, contadores y memorias RAM
- **Tipo:** Clase teórica (2014) | **Año:** 2014 | **Duración:** `02:20:10` | **Fragmentos:** 28 | **Palabras:** 12694
- **VTT original:** `OpenFING/Teorico_2014/vtt_originales/2014_clase_10_memorias_2.vtt` | **JSONL RAG:** `OpenFING/Teorico_2014/2014_clase_10_memorias_2_fragmentos.jsonl`

> **Nota para agentes de IA:** Transcripción automática depurada en párrafos sin invención ni corrección académica del texto hablado. Contrastar términos técnicos contra `02_Apuntes_Teoricos/` y citar `id` + marca temporal.

## Índice de bloques (5 min)

| Bloque | Rango | Palabras | Inicio texto |
|---:|---|---:|---|
| `p001` | `00:00:19 – 00:05:24` | 562 | La vez pasada comenzamos el estudio de los circuitos secuenciales, que eran... |
| `p002` | `00:05:24 – 00:09:26` | 476 | valor de esas entradas el momento en que la entrada de reloj transiciona en... |
| `p003` | `00:10:55 – 00:16:00` | 514 | Es decir, el free flop JK es lo que está punteado. Yo lo que tengo son tres... |
| `p004` | `00:16:00 – 00:21:01` | 582 | salida, la salida va a copiar la otra entrada. Con lo cual, eventualmente, ... |
| `p005` | `00:21:02 – 00:25:28` | 446 | ¿Se entendió esto? ¿Sí? Bien. Otra opción adicional. Este flip-flop, el seg... |
| `p006` | `00:26:08 – 00:31:09` | 465 | Yo quiero construir esta tabla. Sin embargo, ¿qué me convendría hacer dado ... |
| `p007` | `00:31:09 – 00:36:10` | 553 | Perfecto. Esos dos casos son bastante claros. Ahora vamos a ver el primero.... |
| `p008` | `00:36:15 – 00:41:15` | 432 | Y el Q barra vale 1, con lo cual J, esto da 1. Tenemos un reset en 1 y un s... |
| `p009` | `00:41:23 – 00:46:29` | 409 | Esa es la ecuación del flip-flop. tipo JK. Notemos, porque es un error muy ... |
| `p010` | `00:46:29 – 00:51:30` | 200 | Esto es un rs. Fíjate la verdad. Para ponerlo a 1, para hacer un set, tengo... |
| `p011` | `00:51:32 – 00:56:17` | 517 | en la práctica también tienen entradas adicionales de lo que se llama... se... |
| `p012` | `00:56:49 – 01:01:50` | 615 | Los flip-flops a veces tienen otra entrada adicional, los flip-flops sincró... |
| `p013` | `01:01:52 – 01:06:49` | 432 | El flip-flop va a copiar la entrada D en la salida Q. Y no necesariamente e... |
| `p014` | `01:06:55 – 01:10:41` | 225 | son circuitos que básicamente lo que hacen es contar en alguna base, en alg... |
| `p015` | `01:11:59 – 01:16:59` | 541 | Vamos a suponer que todos estos flip-flops son con clock ascendente, con fl... |
| `p016` | `01:17:01 – 01:22:00` | 634 | el siguiente flanco ascendente de surlo. Bien. Bien. El segundo flip flop, ... |
| `p017` | `01:22:02 – 01:26:16` | 390 | por lo menos hasta el siguiente. Esto es un flanco descendente a los efecto... |
| `p018` | `01:27:24 – 01:32:25` | 500 | ¿Se entendió? ¿Sí? Bien, el tema es que usando flip-flop tipo T, lo único q... |
| `p019` | `01:32:26 – 01:37:30` | 419 | Primero se pone 0, 1. Luego, se hace el espejo de esto y se pone 1, 0. Y se... |
| `p020` | `01:37:34 – 01:42:37` | 471 | Entonces, yo puedo hacer esta tabla. Es decir, q2, q1 en n, en n, q0 en n. ... |
| `p021` | `01:42:38 – 01:47:38` | 564 | Es una ecuación temporal que me dice que la salida de instante n más 1 es i... |
| `p022` | `01:47:39 – 01:52:41` | 320 | Por lo tanto, E sub 2 es igual a Q sub 1, L por Q sub 0 negado más... Q2n, ... |
| `p023` | `01:52:41 – 01:57:39` | 491 | Se establece para cada una de las combinaciones de salidas, cuál es la sali... |
| `p024` | `01:57:41 – 02:02:41` | 541 | las memorias RAM. RAM significa Random Access Memory. Otra de esas siglas b... |
| `p025` | `02:02:47 – 02:07:47` | 418 | los n bits de salida y tiene los m bits de entrada. Dos a la m palabras de ... |
| `p026` | `02:07:48 – 02:12:56` | 318 | van a precisar un clock que le diga en qué momento tienen que considerar la... |
| `p027` | `02:12:56 – 02:17:58` | 415 | este d. Si lo conectara así, ¿qué problema tendría? ¿A alguien se le ocurre... |
| `p028` | `02:17:58 – 02:20:10` | 244 | Acá lo que pongo es una lógica que sea el AND entre el opus de Nebel, que s... |

---
## 00:00:19 – 00:05:24

La vez pasada comenzamos el estudio de los circuitos secuenciales, que eran aquellos que a diferencia de los circuitos combinatorios, ¿qué cumplían? ¿Cuál es la característica de los circuitos secuenciales? Bien, sí, sí, está bien. O sea, para decirlo de forma más completa, el valor actual de su salida depende, al igual que en los combinatorios de valor actual de su entrada, pero a diferencia de ellos, también del tiempo o de lo que había existido antes a la entrada, la historia de las entradas. Y dijimos que de esos circuitos secuenciales que tienen capacidad de recordar, capacidad de memoria de lo que pasó antes, íbamos a comenzar el estudio con los circuitos secuenciales más simples, que son los flip-flops.

Y así vimos distintos tipos de flip-flops la vez pasada. ¿Cuál es el flip-flop más sencillo con el que comenzamos el estudio? El RS, exactamente. Y el flip-flop RS básicamente tiene dos entradas, como su nombre lo insinúa, la entrada R y la entrada S. Y una tabla de verdad que básicamente, ¿qué dice? Que si la entrada R está en 1 y la entrada S está en 0, el flip-flop, la salida Q en que está y la salida Q barra en que está. R igual 1, S igual 0. ¿Cuánto vale Q?

0 y Q barra 1. Si al revés, R está en 0 y S vale 1, la salida es 1, 0. Y si ambas entradas están en 0, la salida es... Es igual que el valor de la salida antes. O sea, antes que lleguemos a esa situación de ambas entradas en 0. Y si ambas entradas son 1, las salidas son... Bueno, en realidad las salidas sí tienen un valor. Lo que sucede es que dijimos que las entradas 1, 1 son entradas que en ese circuito de flip-flop RS no son admitidas. ¿Por qué? ¿Por qué no admitíamos entradas 1, 1?

Exacto. Porque si luego cambian las entradas, en particular cambian ambas a 0, queda indeterminado el valor que va a tener la salida Q y la salida QR. Por eso es que los flip-flops RS tienen prohibido, por decirlo así, la combinación de entradas 1, 1. Perfecto. Después dijimos, bueno, un flip-flop que tiene prohibida esa combinación de entradas en un ambiente donde las entradas cambian porque son una función booleana de otras entradas y de otras variables, es complicado. Entonces, ¿qué dijimos que se hacía para poder trabajar un poco en forma más segura con los flip-flops RS?

Le poníamos un sincronismo en principio, un reloj. Y ese sincronismo se podía hacer de dos maneras, dijimos. ¿Cuáles eran? Por nivel y por flanco. Cuando es el reloj o el sincronismo por nivel, ¿qué quiere decir? El FIFLOP tiene una entrada de reloj o entrada de habilitación llamada G. ¿Y cómo se comporta? Exacto. El flip-flop responde a la tabla de verdad cuando la entrada G de habitación está en 1. Si la entrada G de habitación está en 0, es como que su dos entradas R y S estuvieran en 0.

O sea, recuerda lo último. Bien. Y si es por flanco, la entrada de reloj por flanco, ¿qué hace? Exactamente. Las entradas son consideradas, son muestreadas, solamente en la transición de 0 a 1 de la entrada de reloj. No importa cuánto va en las entradas el resto del tiempo, solamente interesa el

## 00:05:24 – 00:09:26

valor de esas entradas el momento en que la entrada de reloj transiciona entre 0 y 1. ¿Bien? Bueno, entonces vimos el flip-flop RS sincrónico en su modalidad nivel y en su modalidad flanco. Y después vimos un par de flip-flops más. ¿Cuáles eran? El D y el T. El D, ¿qué comportamiento tenía? Básicamente guarda un bit de información. Recuerda el valor de entrada al momento del reloj. ¿Y cómo se construía a partir del RS? La entrada D de ese flip-flop tipo D. ¿Cómo se conecta a un flip-flop RS para que ese flip-flop RS funcione como un D?

Sí, con D y su complemento. D donde va y el complemento donde va. D negado es en R y D directo es en S, para que funcione como set y como reset. En función de que D valga 1, si D vale 1, R está en 0 y S está en 1, que quiere decir que pone un 1. Y si D está en 0, negado da 1, R está en 1, S está en 0, con lo cual pone un 0. Perfecto. ¿Y el flip-flop tipo T qué hacía? ¿Qué hacía el flip-flop tipo T? Bien, exacto. Era un flip-flop medio raro, porque lo que hacía la entrada del flip-flop ese era controlar si la salida cambia o no en cada flanco de reloj.

O sea que, en realidad... A diferencia del RS o a diferencia del D, donde la entrada tenía una acción directa sobre la salida, en el caso del T, la entrada lo que hace es modificar el comportamiento respecto al reloj. Y lo que hace es determinar si la salida permanece constante, incambiada, o si la salida cambia. Cambia de 0 a 1 y de 1 a 0. Cada vez que hay un reloj, un flanco de reloj, cambia. Entonces es medio... Es distinto, digamos, respecto a lo que estábamos viendo en los dos flip-flops anteriores. Tanto el RS como el DEC que tiene un comportamiento donde, de alguna forma, su tabla de verdad responde directamente a la entrada.

O sea, no solamente recuerda, sino que también puede ser colocado un valor en función de la entrada. Aquí siempre es en función de lo que había antes. No hay forma de colocar un valor dado en el flip-flop T, en principio. Vamos a ver que hay formas, pero en principio, por la entrada clásica, digamos, la entrada sincrónica, no es posible poner un valor dado en un flip-flop tipo T. Si es posible en el flip-flop RS, sí es posible en el flip-flop tipo D. No es posible en el flip-flop tipo T. Bien, para completar el estudio de los flip-flops, hoy vamos a ver el flip-flop JK. El flip-flop JK se construye en base a dos flip-flops RS sincrónicos por nivel y se hace de la siguiente manera.

## 00:10:55 – 00:16:00

Es decir, el free flop JK es lo que está punteado. Yo lo que tengo son tres entradas, una entrada J, una entrada K y una entrada de clock. Y tiene una salida Q, una salida Q barra. Internamente el circuito está armado con dos free flop RS sincrónicos por nivel con entrada G. Esto es R, esto es S. Y Conectados tal que las salidas del primer flip flop van a las entradas del siguiente. El Q del primero va al R del segundo. El Q barra del primero va al S del segundo.

Y a su vez, las entradas del primero son el AND entre el J y el Q barra. Y la entrada S es el AND entre el K y el Q. La entrada de reloj de clock va directo a la entrada G del primer flip-flop y va negada a la entrada G del segundo flip-flop. Bien. Comencemos a analizar cómo funciona este circuito. O sea, qué es lo que hace para intentar deducir cuál es la tabla de verdad de esto. O sea, cómo es que este flip-flop reacciona a las entradas J y K. Siempre considerando que también hay un reloj, que es un sistema sincrónico.

La primera observación es... Dado que las entradas de habilitación están negadas una de otra, lo que va a suceder es que si la entrada clock general del free-flop JK está en 1, va a estar habilitado el primer free-flop, el free-flop número 1, y va a estar deshabilitado el free-flop número 2, porque su entrada va a ser 0 en la entrada G. En cambio, cuando el clock esté en cero, lo que va a suceder es al revés. El flip-flop 1 va a estar inhibido y el flip-flop 2 va a estar activado. Es decir, va a estar tratando su entrada de habilitación en 1, con lo cual va a responder al valor de las entradas.

Pregunta. Las entradas R y S del free flop 1, ¿pueden cambiar mientras clock esté en 1? Repito la pregunta. Las entradas R y S del free flop número 1, el que está a la izquierda del dibujo, ¿pueden cambiar...? ¿Mientras clock está en 1? ¿Mientras la entrada G de ese flip-flop está en 1? Bien. Tenemos dos posiciones. No y sí.

Por suerte la respuesta era binaria, así que tenemos solamente dos. ¿Quién dijo no? ¿Por ahí? ¿Por qué no? Yo me refiero a las salidas del primero. Mi pregunta es, si yo me pongo a mirar, si yo tuviera capacidad de observar la entrada R y la entrada S esta, mientras G está en 1, ¿cambian o pueden cambiar? ¿Crees que no? Bien. La razón no está muy clara. ¿Quién dijo sí?

¿Por qué sí? Bien, perfecto. Como J y K pueden cambiar, ¿no? Y es de esperar que si todo se comporta más o menos decentemente, Q es negado y Q barra, alguno de los ANDs va a estar en 1. Va a tener, digamos, un 1 en una de las primeras entradas y la otra va a copiar la

## 00:16:00 – 00:21:01

salida, la salida va a copiar la otra entrada. Con lo cual, eventualmente, las entradas R y S del fisiológico número 1 cambian o pueden cambiar en función que cambien j y k. ¿No? Bien, pregunto. ¿Las entradas R y S del fisiológico número 2 pueden cambiar mientras clock está en 0, que quiere decir que la entrada G del fisiológico número 2 está en 1? ¿O pueden llegar a cambiar? Exacto. Al contrario del flip flop número 1, cuyas entradas podrían llegar a cambiar mientras su entrada G está en 1, mientras la entrada G del segundo flip flop está en 1, las entradas R y S no cambian.

¿Por qué no cambian? Porque las entradas R y S del flip flop número 2 son las salidas Q y Q barra del flip flop número 1. Y cuando G está en 1 aquí, en el flip-flop número 2, ¿G en qué está en el 1? En 0. Por lo tanto, si G está en 0 en el flip-flop número 1, ¿qué está haciendo Q y Q barra? Están recordando el valor inmediatamente anterior al momento en que G fue a 0. ¿Se acuerdan cuando vimos el otro día la habitación G? Lo que hacía en realidad era, bueno... Al momento que yo cambio G, hasta ese momento el FIFLO responde a las entradas.

A partir de ese momento recuerda. Recuerda la última transición de 1 a 0 de las entradas R y S. R o S. ¿Ok? Entonces... En realidad, las entradas J y K pueden cambiar todo lo que quieran, mientras clock está en cero, que este señor no cambia, permanece constante. ¿De acuerdo? Esa es la primera observación. La segunda observación...

es que en el instante en que el clock cambia de 1 a 0, ahí ocurren dos cosas básicamente. El flip-flop número 1 establece el valor de sus salidas, porque como hasta ese momento tiene su G en 1, está reaccionando a las entradas. Y en ese momento, inmediatamente posterior, cuando ya la G del segundo está en 1 y la del primero está en 0, el valor del flip-flop número 2 queda determinado por esas salidas Q y Q barra del 1 que están determinadas en ese instante. ¿Por qué? Porque ya después no puede cambiar el flip-flop número 1, con lo cual las salidas del flip-flop número 1 que importan son las mismas.

al momento en que ocurre el cambio de 1 a 0 en la entrada de reloj, que en el resto del ciclo en el que el reloj está en 0. Porque cualquier cambio que hay después no se ve reflejado. Por más que cambien las entradas, las salidas quedan permanentes. ¿Por qué? Porque el primer free-flop está inhibido, está con su g igual 0. Entonces... Si bien este circuito está construido con dos flip-flops sincrónicos por nivel, o sea que tiene entrada habilitación, ¿cómo es su comportamiento?

¿Qué es lo que importó en este caso las entradas J y K? ¿En qué momento importan? ¿Cuándo fijan la salida? La salida total, la salida final. en el flanco descendente del reloj. Cuando pasa de 1 a 0, en ese momento, quedan determinadas las salidas del primer flip-flop y quedan inhibidas de seguir cambiando. Y en ese mismo momento, esas entradas, esas salidas determinan las entradas del segundo flip-flop que queda habilitado y, por lo tanto, determinan las salidas. La primera observación, esto funciona por flanco a pesar de estar construido con flip-flop por nivel.

## 00:21:02 – 00:25:28

¿Se entendió esto? ¿Sí? Bien. Otra opción adicional. Este flip-flop, el segundo flip-flop, ¿Qué valores posibles tiene en su entrada R y S? 0 y 1 y 1 y 0. Bien. Esa respuesta es correcta, efectivamente. Pero, sin embargo, deberíamos verificar algo antes para asegurarla 100%. A ver.

¿En qué caso podría no llegar a ser 1, 0 o 0, 1? Ahora, las entradas R y S del segundo, ¿son qué? Son las salidas Q y Q barra del primero. Q y Q barra de un free flop RS, vimos que siempre son una complemento de otra. Cuando recuerda o cuando se resetea o cuando se setea. ¿Cuál es el único caso en que no se cumplía esa regla? Cuando las dos entradas R y S eran 1, 1. Ahora bien, si nosotros suponemos que... Q y Q barra son siempre uno negado del otro, uno complemento del otro. ¿Es posible que las entradas R y S del primer free flop sean 1-1?

No, ¿por qué? Porque hay un AND por lo menos que va a tener su salida en 0. No sabemos cuál, va a depender si Q está en 0 o si Q está en 1. Pero uno de los dos AND va a estar en 0. Con lo cual la posibilidad de 1-1 no se da. no es posible que R y S sean 1 simultáneamente, por lo cual no es posible que Q y Q barra sean 0 simultáneamente, con lo cual Q y Q barra serían siempre negados. E incluso si los dos fueran 0 simultáneamente, no afecta el hecho que Q se ha negado de cubarra, porque las entradas R y S serían C hasta ahí en recordación.

O sea que en ningún caso posible este circuito tiene la entrada R y la entrada S del segundo flip-flop en algo distinto, en que R sea el complemento de S. Con lo cual, las entradas válidas... Para el segundo flip flop son R igual 1, S igual 0 o R igual 0, S igual 1. Son las únicas. ¿Estamos de acuerdo hasta ahí? O sea, estamos de acuerdo que lo que importa es el valor de J y K en la transición de 1 a 0 del reloj. Eso determina las salidas definitivas, la salida del flip flop número 2. Segundo, estamos de acuerdo que El Q y el Q barra del flip flop número 1 siempre son negados, con lo cual las únicas entradas posibles del flip flop número 2 son 1, 0, 0, 1.

¿OK? Bueno, con todo esto en la cabeza, vamos a tratar de ir mirando si podemos ir construyendo La tabla de verdad de este fi-flop.

## 00:26:08 – 00:31:09

Yo quiero construir esta tabla. Sin embargo, ¿qué me convendría hacer dado cómo funciona este circuito? ¿Qué tabla me convendría hacer en realidad, primero, antes de deducir esta? ¿Qué? No, el reloj siempre debe considerar que Qn es antes del flanco del reloj, hacia abajo, y Qn más 1 es el siguiente. No, después del flanco. Pero si se fijan... Yo para saber la entrada R y S de este, ¿qué tengo acá? Tengo un AND entre quién y quién. Entre J y Q barra. Y acá tengo un AND entre K y Q.

Entonces, capaz que es más fácil, si yo en la idea primero intento armar la tabla JNKNQN, Y ahí sí digo cuánto vale qn más 1. Y entonces acá hago estudio de las posibilidades. ¿Se entiende por qué propongo este análisis? Porque como tengo ANTS ahí, tengo que considerar también, o sea, me conviene por facilidad considerar qué pasaba con ANTS, con el QN antes. Bien. Vamos a ver. Si J y K son ambos 0.

Vamos a hacerlo más fácil, a ver. Vamos a empezar con el 1 que tenga entrada 1. Vamos a empezar con el J igual 0, K igual 1. Si J es 0... y K es 1, vamos a empezar con el caso en el QNSA1, por simplicidad. En ese caso, estoy analizando primero este, la K. Vamos a empezar de los más simples a ir a los un poco más complejos. Si K es, si J es 0, ¿cuánto vale el R del primer free flop?

Si K es 1 y Q vale 1, ¿cuánto vale el S del primer flip-flop? 1. Entonces, este primer flip-flop va a tener R igual 0, S igual 1. Cuando venga el flanco descendente, ¿qué va a pasar en esta salida Q? Va a ser un set, se va a poner un 1. que va a estar en el R acá. Y acá el Q barra va a tener un 0, con lo cual va a tener el flip-flop primero 2, el R en 1. Por lo tanto, la salida Q del segundo flip-flop y por tanto la salida Q del JK. ¿Qué valor va a tener?

0. Bien. El otro caso que es más o menos sencillo de ver es este. J1, K igual 0, Qn igual 0. Si K es 0, S vale 0 del primer flip-flop. Si J es 1 y como QN es 0, QN negado vale 1. 1 da 1. Esto tiene un R igual 1, S igual 0. Este flip-flop, ¿qué hace en el momento de la transición? Hace un reset, pasa a cero, uno.

Cero, uno, en el if-flop número dos, ¿qué es lo que hace? Hace un set. Por lo tanto, la salida es q sub n más uno, ¿vale? Uno.

## 00:31:09 – 00:36:10

Perfecto. Esos dos casos son bastante claros. Ahora vamos a ver el primero. Vamos a ver el J igual 0, K igual 0. Y vamos a analizar dos casos, el 0 y el 1. Si las dos entradas J y K de este fisiopestal en 0, ¿qué es lo que hace... Este FIFLOP. Este FIFLOP recuerda lo anterior. ¿No? O sea, este FIFLOP, si J y K son ambos ceros, acá tengo cero en S, tengo cero en R, con lo cual Q y Q barra no cambian, quedan igual que estaban antes.

Y si... Q y Q barra quedan igual que estaban antes del flip flop número 1. ¿Qué pasa con las entradas R y S del flip flop número 2? Son las mismas que había antes. O sea, si estaba en 1, 0, siguen en 1, 0. Y si estaban en 0, 1, siguen en 0, 1. Porque el flip flop número 1 no cambió. Por lo tanto, ¿qué pasa con el flip flop número 2? ¿Qué pasa con el flip flop número 2? Queda igual. Porque en realidad, si bien estoy haciendo un set o un reset, no estoy en memoria, no estoy en conservar lo anterior, el número 2, las entradas no son 0, 0, son 1, 0 o 0, 1.

Pero sin embargo, esas entradas 0, 1 o 1, 0 son exactamente las mismas que había antes, que había en instante n. Entonces, si son las mismas que había al principio de esta gente n y por lo tanto setearon a q en 0 o a q en 1 y su q barra respectivo, y nada cambia, nada cambia. Entonces, ¿cuánto vale q sub n más 1 si antes q sub n era 0? Vale 0. Y si q sub n era 1, vale 1. Bien. ¿Estamos de acuerdo con eso?

¿Sí? Vamos a ver el caso J igual 0, K igual 1, QN igual 0. Si J vale 0, R vale 0. Y K vale 1, pero Q vale 0. Por lo tanto, ¿cuánto vale S? 0. Este free flop está en modo recordación. Por el resalimiento análogo al que hicimos recién, el free flop número 1 no cambia. Y por tanto, ¿qué pasa con el free flop número 2? Tampoco cambia.

Si Q sub n valía 0, Q sub n más 1 vale 0. Bien, vamos a hacer el caso ahora J igual 1, K igual 0, QN igual 1. J, perdón, K vale 0, con lo cual S vale 0. ¿De acuerdo? J vale 1, pero Q barra, ¿cuánto vale? Como Q vale 1, Q barra vale 0. 1 and 0 da 0. Con lo cual R del primer flip-flop vale 0, S del primer flip-flop vale 0. ¿Qué pasa con el primer flip-flop? Está recordando.

Sus salidas no cambian. Si las salidas del primer flip-flop no cambian, ¿qué sucede con las salidas del segundo flip-flop? Tampoco cambian. ¿En cuánto queda Q sub n más 1? En 1, porque Q sub n vale 1. Bueno, y ahora vamos a los dos últimos casos. En estos últimos casos valen 1 ambas entradas del flip-flop JK. J es 1, K es 1. Primer caso, Q sub n igual 0. Entonces, Q sub n es 0...

0 and 1 da 0, quiere decir que el S da 0.

## 00:36:15 – 00:41:15

Y el Q barra vale 1, con lo cual J, esto da 1. Tenemos un reset en 1 y un set en 0 en el primer free flop. La entrada r, el primer free flop, es j igual 1 and q barra, que da 1, porque es 0 en el primer caso. Mientras que s es el and entre 1, que es k, y q, que es 0, con lo cual da 0. Entonces es r igual 1, s igual 0. ¿Qué hace ese flip-flop número 1 en el momento en que el clock va hacia abajo? ¿Cómo quedan sus salidas? 0, 1. ¿Por qué?

Porque hace un reset. R está en 1, S está en 0, hace un reset, queda 0, 1. ¿Qué hace el flip-flop número 2 en el momento en que el reloj va hacia 0 y sus entradas pasan a ser 0? Dije, 0, 1. Hace un set. Por lo tanto, q sub n más 1, ¿cuánto es? 1. Y finalmente, ¿se entendió esto? ¿Sí? Cuando las tres entradas son 1, ¿qué sucede? J igual 1, el AND con Q barra que es 0 me da 0.

Tengo un 0 en la R del primer flip-flop. K vale 1 y Q vale 1 también. 1 AND 1 me da 1. Tengo un 1 en el set. ¿Qué hace el primer flip-flop en el flanco descendente del reloj? Si tiene entrada R igual 0 y S igual 1. Hace un set. Si el primer flip-flop hace un set, ¿cómo quedan las entradas del segundo flip-flop? Queda R igual 0, S igual 1. Por lo tanto, ¿qué es lo que hace el segundo flip-flop? ¿Perdón?

Dije al revés. Sí, puede ser que dije al revés, está bien, sí, sí, sí. K igual 1 con Q. Queda el set 1. Entonces queda 1, 0. Queda el R igual 1 y el S igual 0 en el segundo flip-flop. Por lo tanto hace un reset. ¿Cuánto vale Q sobre N más 1? 0. Perfecto. Bueno, podríamos intentar hallar la ecuación del flip-flop.

¿Se acuerdan que habíamos visto la ecuación del flip-flop tipo D, el flip-flop tipo T? ¿Cómo harían la ecuación de este flip-flop? ¿Cómo se les ocurre hacer la ecuación del flip-flop? ¿Sacar no? Exacto. Vamos a sacar no. Entonces vale 1 en 0, 0, 1. Vale 1 en 1, 0, 0. Vale 1 en 1, 0, 1 y vale 1 en 1, 1, 0. Entonces vamos a minimizar así y así. Entonces Qn más 1 es igual a este que es JnQn barra.

más este que es K barra QN.

## 00:41:23 – 00:46:29

Esa es la ecuación del flip-flop. tipo JK. Notemos, porque es un error muy común, QN más 1 es JQN barra, que es muy parecido a esta AN de arriba, OR Q barra, K barra Q barra, que no es el AND acá abajo. El AND acá abajo es KQ. Tengan cuidado porque muchas veces o se acuerdan de la ecuación del free flop e intentan dibujarlo como si fuera la ecuación, o al revés, se acuerdan del dibujo e intentan encontrar la ecuación y se olvidan de la barra que hay en la K.

Y ahora entonces que tenemos la ecuación, queda más fácil ver esta tabla de verdad reducida. Si J es 0 y K es 0, ¿cuál es el valor de Qn más 1? Es Qn. Si J igual 0, K igual 1. 0. Si J igual 1 y K igual 0, ¿por qué 1? ¿Qué? No, digamos. Si J es 1 y K es 0, esto te queda QN barra más QN. QN barra más QN que es igual.

A más A barra es 1 siempre. Y si ambos son 1, ¿qué da? Da QN negado. Notemos que a pesar de que el JK está construido con flip-flop RS, que tiene la entrada 1-1 prohibida, la combinación 1-1 prohibida, el flip-flop JK no tiene ninguna combinación de entradas prohibida. Todas son válidas y hacen algo. Incluso la 1-1. La 1-1 lo que provoca es que la salida cambie. Cambie, digamos, con mute de 0 a 1 y de 1 a 0. Esta característica, o mejor dicho, la tabla de verdad que tiene el FreeFlop JK, me permite utilizar el FreeFlop JK como FreeFlop universal.

¿Qué quiere decir? que yo puedo construir cualquier otro FIFLOPS, o sea, un RS, un D o un T, a partir del JK. Veámoslo. Si yo tengo un JK, ¿cómo armo un RS? ¿Cómo construyo un RS sincrónico, por flanco, a partir de un JK? Fíjense que los JK siempre son sincrónicos por flanco. No hay forma de construir un JK que no sea de esa manera. ¿Cómo construyo un RS? ¿Qué? Ya está.

Sí, me falta poner el nombre de las patas. ¿Qué hago? Lado de vuelta, ¿no? El jota se comporta como qué? El jota es un reset, ¿no? No, perdón, es un set. Esta es el set y esta es el reset. Entonces, esto es q, esto es q barra, esto, y claro que tenemos el clock, ¿no?

## 00:46:29 – 00:51:30

Esto es un rs. Fíjate la verdad. Para ponerlo a 1, para hacer un set, tengo que poner j en 1. Y la ventaja que tiene sobre el RS es que admite 1, 1. No tiene problemas en que 1 sea 1, 1. O sea, es determinista en el caso que sea 1, 1. Bien, ¿cómo hacemos un D? D a J y la negación de D acá. ¿Se acuerdan que en el D, cuando lo construimos a partir de un RS, conectábamos el D a la S y el negado de D al R?

Bueno, acá hacemos lo mismo. Dado que el S es el J, el D va directo al J y negado al K. ¿Y cómo hacemos un flip-flop tipo T? Esto es el RS, esto es el D, nos falta el T. La entrada T la pongo directamente al J y al K. Entonces, cuando J igual K igual 0, recuerda, y cuando J igual K igual 1, conmuta. Eso es lo que hacía el filósofo tipo T de acuerdo a la ecuación que vimos la clase pasada. ¿Sí? ¿Se entendió?

Preguntas. ¿Preguntas? Bien. Este es el comportamiento sincrónico de los flip-flops. Ahora bien, los flip-flops

## 00:51:32 – 00:56:17

en la práctica también tienen entradas adicionales de lo que se llama... set y clear. Las entradas set y clear, vamos a verlo para un free flop tipo JK. Son entradas las que se llaman asincrónicas. Esto es, la entrada set y la entrada clear reaccionan al valor actual de la entrada respectiva y no importa en qué esté el clock. Entonces, son entradas asincrónicas. La entrada son normalmente, además, Tienen lógica negada, que quiere decir que para ser activas tienen que estar en 0.

Para que hagan su efecto, tienen que estar en 0. Y lo que hace la entrada set es colocar el free flop en 1, 0, o sea, en q igual 1 y q barra en 0. Y la entrada clear también se llama a veces preset. Esta se llama a veces prompt. A veces llaman, esta se llama reset y esta se llama preset. La entrada clear lo que hace es poner Q en 0 y Q barra en 1. Nuevamente, en forma asincrónica sin importar el valor de J y K y sin importar el clock. Mientras una de esas dos entradas esté en cero, la salida va a responder a lo determinado por estas entradas asincrónicas.

Solamente cuando ambas entradas estén inactivas, quiere decir en uno ambas, el free flop se va a comportar como la tabla de verdad que vimos. Esto que dibujamos para un JK es válido también para un free flop tipo D o un free flop tipo T. O sea, tienen entradas de clear y de set asincrónico. ¿Para qué se usa esto? Exactamente. Se usa para fijar el valor inicial del FIFLO. Nosotros vamos a ver que cuando vamos a usar los FIFLO en circuitos, Muchas veces nos va a interesar que el circuito comience en un valor conocido de sus variables booleanas, en este caso de la salida de FIFLOPS.

O sea, no me sirve que arranque en cualquier lugar. Tiene que arrancar en un valor conocido. Todo en cero, todos en unos, combinación de ceros y unos, lo que sea. Típicamente se arranca todo en cero, pero puede variar. La forma, cuando yo conecto un flip-flop, en realidad no estoy muy seguro de en qué valor puede llegar a arrancar, va a depender de la electrónica interna del flip-flop de acuerdo a lo que vimos. Entonces lo que hago es, mediante una señal que se genera típicamente con la fuente de alimentación, es una señal de reset general del circuito, lo que hago es conectar esa señal de reset negada, por decirlo así, a todas las entradas set o clear que correspondan y de esa manera me aseguro un valor inicial apropiado para todos los flip-flops.

Por eso es que se usa en forma asincrónica. No importa el reloj, pongo todo a cero, todo a uno combinado como quiera y luego la señal reset desaparece porque dura un cierto tiempo. O sea, dura hasta que se estabilice la fuente, típicamente, hasta que llegue al valor correcto de tensión, de diferencia de potencial, y a partir de ahí dejo que el circuito funcione. ¿Ok?

## 00:56:49 – 01:01:50

Los flip-flops a veces tienen otra entrada adicional, los flip-flops sincrónicos por flanco, que es la llamada entrada de Clock Enable. ¿Qué problema hay? ¿O qué problema pretende resolver, pretende simplificar la existencia de esta entrada? ¿Se acuerdan, por ejemplo, cuando dijimos flip-flops tipo D? Dijimos que el flip-flop tipo D lo que hacía era almacenar, recordar el valor de la entrada D que había ocurrido en el último flanco del reloj, del clock, de la entrada clock. Si yo quiero usar el flip-flop tipo D como un dispositivo de almacenamiento de un bit, como bien dije ustedes al principio de la clase, recordando lo que habíamos dicho la vez pasada, Yo tengo que poder determinar en qué momento le aplico el reloj y en qué momento no se lo aplico.

Si yo dejo que ese reloj sea el reloj del sistema, el reloj del sistema es una onda cuadrada, o sea, es algo que está cambiando constantemente entre 0 y 1. O sea que en cada ciclo del reloj va a ocurrir un cambio. No siempre ese cambio va a ser el que yo quiero, porque yo capaz que tengo que guardarme un valor durante muchos ciclos del reloj del sistema. El reloj principal, el que marca el comportamiento global de la computadora, del sistema electrónico. Entonces, ¿qué podría hacer? Bueno, lo que podría hacer es agarrar y ponerle un AND acá. Aquí pongo el clock del sistema y acá pongo una Función H, que es la habilitación de ese flip-flop.

Entonces, con una cierta lógica, yo pongo, yo determino cuándo que tengo que dejar pasar el reloj, que en definitiva lo que va a hacer es determinar en qué momento yo voy a guardar el valor de D en el flip-flop. ¿Por qué? Porque solamente cuando H esté en 1, yo voy a permitir que haya un flanco de reloj en el en la entrada del fiflop, la entrada del reloj del fiflop, y por lo tanto va a ser en ese momento en que yo guarde el valor de D. Bien. Eso es lo que quiero hacer. Ese es el objetivo. El objetivo es...

decidir mediante una expresión booleana, mediante determinada función booleana que dependerá de otros factores, en qué momento ese flip-flop va a reaccionar al clock del sistema. Ahora bien, esta solución tiene un inconveniente. Sí. El problema es, primero, la función H... como cualquier otra función booleana, va a estar expresada o realizada a través de un circuito booleano, un circuito lógico. Por lo tanto, potencialmente, hasta que h llegue al valor que yo quiero, que es la expresión booleana de las variables en juego, va a estar cambiando entre 0 y 1.

¿Se acuerdan del tema de la propagación que estudiamos, de que los distintos caminos que pueden recorrer las entradas para impactar la salida? Me puede determinar que las salidas fluctúen hasta que se estabilicen en el valor correcto. Entonces el H, hasta que llega a valer 0 o valer 1, cuando yo quiero que valga 0 o que valga 1, en el intermedio puede tomar valores distintos. El tema es que si eso ocurre mientras el clock del sistema está en valor 1, Las transiciones de 0 a 1 que haya en el H, ¿qué van a generar? Van a generar que la salida del AND, el clock está en 1, el H está en 0, la salida del AND está en 0. Pero cuando el H pase al 1, aunque sea transitoriamente, la salida del AND va a pasar a 1.

¿Eso qué es? Eso es un flanco en el reloj del flip-flop. ¿Y qué pasa si hay un flanco en el reloj del flip-flop?

## 01:01:52 – 01:06:49

El flip-flop va a copiar la entrada D en la salida Q. Y no necesariamente esa transición de H era la que yo quería. Es más, yo la transición de H que me debería importar es cuando el clock del sistema vale... El valor de h que me importa debería ser únicamente el que ocurre en la transición entre 0 y 1 del clock del sistema, porque eso es un clock. ¿Se entiende? Entonces, si yo hago esto, introduzco flancos espurios, o potencialmente introduzco flancos no deseados espurios, en la entrada del free-flop. Con lo cual, ¿qué va a suceder? va a suceder que voy a estar cargando en el flip-flop valores que yo no quiero.

Valores que no son los deseados. Entonces, esto no se puede hacer. Por lo menos, no se puede hacer así. Hay una manera segura de hacer esto, que se las dejo para que la analicen y la piensen. Hay una forma de hacer esto segura. O sea, tener una entrada H de habilitación que diga cuándo yo quiero copiar el valor D de la entrada y que no tenga el problema de los espurios. se puede hacer con puertas externas al free-flop y hay un circuito que lo resuelve. Piénsenlo.

Si no quieren pensar, están las notas. Pero piénsenlo. Así se ejercita un poco la imaginación. Lo que sucede es que los fabricantes de free-flop lo que hacen es poner ese circuito adentro del free-flop. Y entonces me entregan free-flops que tienen en realidad una entrada adicional que le llama G o Clock Enable o como ustedes quieran denominarlo, que lo que básicamente hace esta, esta es la entrada H, es la que habilita al Free Flop a reaccionar al flanco del reloj. Si CE está en 0, el Free Flop no hace nada más que recordar.

Si la entrada CE está en 1, el flip-flop reacciona al flanco del reloj copiando la entrada D que haya en el momento del flanco del reloj a su salida Q. Entonces la idea es levantar CE solamente en el flanco del reloj que me interese guardar el bit y dejarlo en cero, la entrada CE. O sea, es igual que lo que habíamos dicho de esta variable de habilitación H. ¿OK? ¿Se entendió? ¿Preguntas de flip-flops? Bueno, si no hay preguntas, vamos a pasar a estudiar otro circuito secuencial un poco más complejo.

De hecho, este circuito secuencial se construye con flip-flops, con muchos flip-flops. Pero, digamos, sigue siendo un circuito secuencial bastante particular. ¿A qué me estoy refiriendo? Me estoy refiriendo a los contadores. Los circuitos contadores

## 01:06:55 – 01:10:41

son circuitos que básicamente lo que hacen es contar en alguna base, en algún sistema de numeración, en algún formato, siempre con números expresados en binario, pero con cierto rango, digamos, contar qué, contar transiciones en la entrada de reloj, o contar transiciones en una entrada, una sola entrada que típicamente es la entrada de reloj, Y lo que hacen en los contadores es contar cuántas veces cambia. O sea, contar transiciones de 0 a 1 en el reloj. Bien. Vamos a ver primero el siguiente circuito.

O sea, considero tres free-flops tipo T. Al primero le conecto en su entrada de prompt. Los tres free-flops tipo T tienen su entrada T a el valor de la fuente. Quiere decir que esa lógica es 1. Su entrada lógica T es 1. La entrada de reloj del primer free-flop, el 0, va directamente a la entrada de reloj general. la entrada de reloj del sistema. La entrada de reloj del segundo flip-flop, flip-flop número uno, se conecta a la salida Q del primero, del flip-flop cero. Y así, lo mismo con el flip-flop número tres, el tercer flip-flop, que es el número dos, cuya entrada de reloj se conecta a la salida Q del medio, del flip-flop número uno.

Entonces tenemos ese circuito. Vamos a hacer un diagrama en el tiempo para ver cómo se comporta.

## 01:11:59 – 01:16:59

Vamos a suponer que todos estos flip-flops son con clock ascendente, con flanco ascendente. De hecho, la mayoría de flip-flops tienen ese clock así, o sea, se construyen con el flanco ascendente del reloj. Sincrónicos por flanco ascendente. Bien. Vamos a suponer... Vamos a suponer que todas las salidas están en cero al momento que comenzamos nuestro análisis. O sea, la salida del primer, segundo y tercer flip flop están en cero. Y viene el primer flanco de reloj.

¿Qué sucede? ¿Qué sucede con el primer flip-flop? El flip-flop número 0, cuya entrada T está en 1 y su entrada del reloj cambia de 0 a 1, tiene un flanco. ¿Qué hace la salida, que estaba en 0? ¿Sigue en 0 o pasa a 1? Pasa a 1, ¿por qué? Porque el flip-flop tipo T, cuya entrada está en 1, ¿qué es lo que hace? Conmuta entre 0 y 1 y 1 es 0 en función del flanco de reloj. En cada flanco pasa al opuesto, pasa al complemento de lo que tenía antes. Si estaba en 0 pasa a 1, si estaba en 1 pasa a 0. Como estaba en 0 pasa a 1.

Y por lo menos hasta el siguiente flanco de reloj no va a cambiar porque esto es sincrónico por flanco. Ahora bien, Q0, ¿a dónde está conectado? Está conectado al segundo flip-flop, a la entrada de reloj del flip-flop número 1. Y a los efectos de la entrada de reloj del flip-flop número 1, ¿qué está sucediendo? Hay un flanco entre 0 y 1 en la entrada de reloj del segundo flip-flop. Entonces, ¿qué va a suceder con Q1? Q1 estaba en 0, dijimos. Asumimos que estaba en 0. Como tiene una transición entre 0 y 1 en su entrada de reloj, ¿qué es lo que hace? Su entrada T también está en 1.

Por lo tanto, el comportamiento del flip-flop tipo T, ¿cuál es? Es fácil, por suerte el binario lo bueno que tiene es que hay solamente dos chances. O queda en cero o pasa a uno. ¿Qué opinan ustedes? Pasa a uno. Muy bien. Pasa a uno. Y va a quedar en uno por lo menos hasta el siguiente ciclo al ojo. Acá tengo un flanco y acá resulta que también tengo una transición entre cero y uno. en la salida Q sub 1, que casualmente está conectada a qué?

Está conectada a la entrada de reloj del último flip-flop, el flip-flop 2, que también tiene su entrada T en 1. Con lo cual, como tiene su entrada T en 1, ¿qué va a ser su salida Q sub 2? Que estaba en 0 cuando vea un flanco de reloj en su entrada de clock. va a pasar a 1, con lo cual también Q2 pasa a 1. Bien. Vamos a ver el siguiente flanco de reloj, de reloj general. En el siguiente flanco de reloj va a haber nuevamente un flanco ascendente de 0 a 1 en la entrada del primer flip-flop. Friop tipo T con la entrada T en 1.

¿Qué va a ser la salida Q sub 0? Va a cambiar. Está en 1, va a pasar a 0. Y luego va a seguir en 0 hasta por lo menos

## 01:17:01 – 01:22:00

el siguiente flanco ascendente de surlo. Bien. Bien. El segundo flip flop, el del medio, el de salida Q1, ¿cambia? ¿Por qué? No hay flanco. O en realidad, hay un flanco descendente del reloj, pero flancos descendentes no activan. Activan, en este caso dijimos, los ascendentes. Entonces, Q1 sigue valiendo 1, por lo menos 1. Hasta el siguiente flanco del reloj. ¿Qué pasa con Q2?

En Q2 ni siquiera hay un flanco de nada. Por lo tanto, si no hay flanco en la entrada del último flip-flop, ¿qué sucede? Su salida no cambia. Entonces Q2 sigue en 1. Vamos a ver qué pasa en el tercer flanco. flanco ascendente del reloj general, de la entrada principal. Hay un flanco ascendente en la entrada de reloj del primer free-flop. ¿Qué hace el primer free-flop? Conmuta. Ahora estaba en cero, con lo cual, ¿qué hace?

Conmuta a uno. Y permanece en uno por lo menos hasta el siguiente flanco de reloj, de su entrada de reloj. Ahora bien, ¿qué pasó? Ahora... Hay una transición de 0 a 1 en la salida Q0, que a su vez es la entrada de reloj del segundo flip-flop, el del medio. Por tanto, ¿qué va a pasar con la salida del segundo flip-flop? Pasa a 0 con muta. Dado que está en 1, pasa a 0 y va a seguir en 0 por lo menos hasta el siguiente flanco de reloj principal.

Bien. Ahora sí se generó un flanco en la salida Q1, que es la entrada de reloj del último flip-flop. Pero ese flanco, ¿cómo es? Descendente. El flip-flop 2, el último, ¿actúa? No, no actúa. Entonces, como no actúa, no cambia nada y sigue valiendo 1. Vamos al cuarto flanco de reloj principal. Bueno, ya creo que más o menos ya descubrieron cómo es la lógica esta. El primer free flop, ¿qué hace?

Estaba en 1, pasa a 0. El free flop del medio, el Q1, ve un flanco, pero ese flanco es descendente. Como el flanco es descendente, no cambia. El free flop de arriba ni siquiera ve un flanco, con lo cual no hay flanco, no hay cambio. Llegamos así al quinto flanco ascendente del reloj principal. ¿Hasta acá me siguen? ¿Sí? En el quinto. ¿Qué hace el primer free-flop?

El free-flop Q0 pasa de 0 a 1. Como pasa de 0 a 1, se genera un flanco ascendente en la salida Q0, que a su vez es un flanco ascendente en la entrada del reloj del medio. Con lo cual, ¿qué hace Q1? Q1 cambia con muta de 0 a 1. Como Q1 cambia de 0 a 1, se genera un flanco ascendente en Q1 que es igual a la entrada de reloj del último flip-flop. El último flip-flop ve un flanco ascendente en su entrada de reloj que hace ese último flip-flop. Pasa a 0 porque estaba en 1, tiene que cambiar. Sigue en 0, por lo menos hasta el sexto. flanco ascendente del reloj principal.

¿Qué va a suceder ahí? Bueno, el flip-flop 0 pasa a 0 y sigue en 0 hasta el siguiente. El flip-flop 1 ve un flanco, pues ese flanco es descendente, por lo tanto no cambia. Y el flip-flop 2 tampoco cambia porque ni siquiera ve flanco. Cuando llegamos al séptimo flanco del reloj, Sucede que tenemos una nueva transición a 1, que va a durar hasta por lo menos el próximo flanco. Esa transición es vista como una transición ascendente, un flanco ascendente por la entrada del reloj del midi o el Q1.

¿Qué es lo que hace? Baja 0, sigue en 0. El de arriba ve un flanco, pero ese flanco es descendente, con lo cual no cambia. Y así llegamos al octavo flanco ascendente del reloj principal. El free flop cero vuelve a cambiar a cero,

## 01:22:02 – 01:26:16

por lo menos hasta el siguiente. Esto es un flanco descendente a los efectos del free flop número uno, el que está en el medio, con lo cual en el medio no cambia, sigue en cero. y ni siquiera hay flanco en el de arriba, el de arriba sigue en cero. Y así llegamos al noveno. Cuando viene el noveno, resulta que hay un flanco ascendente en el reloj del Q0, que hace cambiar su salida de 0 a 1, lo que en definitiva es un flanco ascendente a los efectos de la entrada de reloj del segundo, del flip-flop número 1, que está en el medio, lo que provoca un cambio que es visto por la entrada del reloj del último flip-flop como un flanco ascendente, con lo cual tenemos esta situación. Bien.

¿Tengo que seguir razonando? ¿Por qué no? Porque se repite. Ya llegué al mismo caso de partida. Partí las tres salidas en 0 y pasé a las tres salidas en 1. Obviamente, todo esto es cíclico. Con lo cual, si sigo haciendo razonamiento, voy a llegar a las mismas salidas. Bueno. Veamos, acá tengo 1 1 1, acá tengo 1 1 0, acá tengo 1 0 1, acá tengo 1 0 0, acá tengo 0 1 1, acá tengo...

Acá tengo 0, 1, 0. Acá tengo 0, 0, 1. Y acá tengo 0, 0, 0. Y así cíclicamente. ¿Qué es ese circuito que construí? Una pista. Lo enumeré, las salidas Q2, Q1 y Q0. ¿Habrá sido arbitrario? ¿Habría sido porque se me antojó? ¿Qué? ¿Qué? Bien, cuenta los flancos ascendentes del reloj principal y lo representa en binario.

Sí, estoy de acuerdo. No. En reverse. Bueno, complementa uno, está bien. En descendente. Es un contador descendente en binario de flancos de reloj de entrada. Porque fíjense en... ¿Esto qué es? Si lo leo como que este es el más significativo, este es el menos significativo, como el índice lo indica, esto es 1, 1, 1. ¿Qué es 1, 1, 1?

7. 1, 1, 0. ¿Qué es 1, 1, 0? 6. 1, 0, 1. ¿Qué es 1, 0, 1? 5. 1, 0, 0, 4, 0, 1, 1, 3, 0, 1, 0, 2, 0, 0, 1, 1, 0, 0, 0, 0 y luego vuelvo a hacer el 7, 6, 5, 4, 3, 2, 1, 0 y así sucesivamente.

## 01:27:24 – 01:32:25

¿Se entendió? ¿Sí? Bien, el tema es que usando flip-flop tipo T, lo único que puedo lograr son contrabes binarios. Pues, ¿qué hace básicamente el flip-flop tipo T? Conectado, concentrado en uno, ¿qué es lo que hace? Hace que en salida cambie... a la mitad de la velocidad que cambia la entrada de reloj. ¿No? Fíjense en que por cada dos cambios en la entrada de reloj, hay un cambio en la salida Q. Si ustedes se fijan, esta onda cuadrada es el doble de rápida que esta onda cuadrada.

El periodo, ¿saben lo que es el periodo? El periodo es el tiempo que hay entre dos transiciones del reloj, entre dos fases iguales de la onda cuadrada. ¿Cómo es el periodo de la salida Q respecto al periodo del clock? El doble. Eso significa que la frecuencia es la mitad. ¿No se acuerdan que la frecuencia es el inverso del periodo? Perfecto. Entonces... Si uno se fija en una tabla de números binarios, ¿qué observa? Observa que si la primera columna, digamos la columna más a la derecha, la del bit menos significativo, cambia 0, 1, 0, 1, 0, 1, ¿qué sucede con la columna del bit siguiente?

Cambia cada dos de los otros. O sea que la frecuencia de cambio es la mitad... de la primera columna. Y a su vez, la tercera columna, la más significativa, cambia la mitad de veces que cambia la del medio, que cambia la mitad de veces que cambia la primera. O sea que en cada columna de un número binario contando, en forma incremental o decrementando, hay una relación 2 a 1 entre las velocidades de cambio. Justo lo que hace un flip-flop tipo T. Con lo cual, FIFLOPS tipo T es una forma más fácil de construir contadores binarios puros. ¿Por qué digo binarios puros? Porque siempre cuentan en binario y siempre cuentan cuál es el módulo de un contador de este tipo.

Dos a la cantidad de FIFLOPS, exactamente. Siempre cuentan en binario y cuentan una potencia de dos cosas o potencia de dos flancos de reloj de entrada. Ahora bien, a mí me gustaría potencialmente hacer otro tipo de contadores. que contaban de otra forma, que contaban de otra manera. Entonces, vamos a ver cómo hacemos contadores de otro tipo con otro tipo de Free Flop. Vamos a ver una técnica de diseño de contadores genéricos que se van a construir con Free Flop tipo D. Y, por ejemplo, vamos a elegir que esta salida sea, por ejemplo, la que corresponde a lo que se llama el código GREY.

El código GREY Es una manera de contar, o es una manera de armar una secuencia de números binarios que tiene una particularidad. También va a ser en principio potencia de 2, por la forma que vamos a construirlo. Pero luego vamos a ver otro ejemplo donde podemos hacerlo más genérico. ¿Cómo se arma un código de Gray? Un código de Gray se arma así, mediante el siguiente algoritmo.

## 01:32:26 – 01:37:30

Primero se pone 0, 1. Luego, se hace el espejo de esto y se pone 1, 0. Y se le agrega un 1 acá, asumiendo que acá... hay ceros. ¿De acuerdo? O sea, si quieren vamos a ir por etapas, así ven cómo se va construyendo. Entonces tengo esto. De esto paso a 0, 0, 0, 1, 1, 1, 1, 0. Y ahora le hago de vuelta el espejo y me queda... 1, 0, 1, 1, 0, 1, 0, 0.

Y entonces le agrego un 0 adelante, al principio. Y entonces, a partir del código gray de un bit solo, que es 01, armé un código gray primero de dos bits, que es 00, 01, 11, 10. Y a partir del código de dos bits, armé el de tres bits, que es aquel. Siempre haciendo el mismo truco. La cantidad de bits anterior, le hago el espejo, le agrego 0 y 1 adelante. ¿Qué propiedad tiene esta forma de contar? que entre dos consecutivos, cualquiera sean, solo cambia un bit.

¿No? Se fijan, de aquí a aquí cambia un bit, de aquí a aquí cambia un bit, de aquí a aquí cambia un bit, de aquí a aquí cambia un bit, de aquí a aquí cambia un bit, de aquí a aquí cambia un bit, de aquí a aquí cambia un bit. Por la forma que la construí, logré el efecto de que entre dos números consecutivos de este código, de este sistema de numeración, por decirlo así, de codificación, cambia solamente un bit. Entonces, vamos a proponernos construir un contador de tres bits que cuente en código gray de tres bits. O sea, que la cuenta siga esto, siga esta secuencia.

¿Puedo hacerlo con Freeslop tipo T? Si bien es binario y si bien es de un número potencia de dos estados, potencia de dos cuentas, el problema que tiene es que no se cumple la otra regla, que es la regla de las frecuencias de cambio, de la velocidad de cambio. Porque no vale, si uno mira acá, Bueno, sí, está por ahí, se parece, pero no, está más complicada de armarla. No es un número binario enganchado así en forma directa. Bueno, entonces vamos a hacerlo con flip-flop tipo D. Aprovechando la propiedad, aprovechando la propiedad de que el flip-flop tipo D, para lograr una cierta salida en el instante n más 1, ¿qué tengo que hacer?

Tengo que poner en la entrada... En instante n, lo que quiero que haya es instante n más 1.

## 01:37:34 – 01:42:37

Entonces, yo puedo hacer esta tabla. Es decir, q2, q1 en n, en n, q0 en n. ¿Y qué quiero que haya en q2 en n más 1, q1 en n más 1, q0 en n más 1? Y acá decir... 0 0 0 0 0 1, 0 1 0 0 1 1, 1 0 0, 1 0 1, 1 1 0, 1 1 1. Entonces, ¿cómo diseño mi contador? Diciendo, la cuenta que siga 0 0 0 es la que yo quiero que sea.

¿Cuál es la próxima cuenta de 000? De acuerdo a este código gray, ¿cuál debería ser la salida de los flip-flops del contador de definitiva en el próximo ciclo de reloj? Si las salidas actualmente valen 000. 001. Perfecto. 0, 0, 1. Ahora bien, si las salidas ahora son 0, 0, 1, ¿cuál deberían ser las salidas en instante n más 1 para que sigan la cuenta del código gray? Tendrían que ser 0, 1, 1.

0, 1, 1. Bien. Si las salidas ahora en instante n fueran 0, 1, 0, ¿cuál deberían ser las salidas en instante n más 1? Si son 0, 1, 0, estamos en este caso, yo quiero que a continuación salga 1, 1, 0. 1, 1, 0. Si las salidas ahora, instante n, son 0, 1, 1, ¿qué quiero que valgan en instante n más 1? Quiero que sean 0, 1, 0.

0, 1, 0. Si las salidas ahora, instante n, son 1, 0, 0, ¿cuánto quiero que valgan en n más 1? Quiero que valgan, el siguiente de 1, 0, 0 es... Cíclico 0, 0, 0. Si ahora son 1, 0, 1, las siguientes son 1, 0, 0. Si actualmente son 1, 1, 0, quiero que las siguientes sean 1, 1, 1. Y si son ahora 1, 1, 1, quiero que sean 1, 0, 1. ¿Estamos de acuerdo de que esta es la tabla de verdad temporal del contador de código grey? ¿Qué es la tabla de verdad temporal? La que me vincula la salida actual con la salida siguiente.

Bueno, ¿y qué haríamos ahora? Carnot. Proponen Carnot. ¿Puedo hacer Carnot? No, ¿por qué? Exacto. Esto si bien es una tabla de verdad, como dije, es una tabla de verdad temporal. Estos valores acá son en un instante de tiempo distintos que estos valores acá. ¿Por qué? Las funciones que yo puedo implementar por Carnot, simplificar por Carnot, implementar en forma jerárquica, son funciones en el mismo instante de tiempo, son circuitos combinatorios.

¿Se acuerdan que los circuitos combinatorios están evaluados en el mismo instante de tiempo? Bien, ¿qué hago entonces? Nos vamos. Huimos. ¿Por qué se les ocurre que dije de usar fisiotipo D? ¿Y cuál es la ecuación del fisióptipo D? Exacto. ¿Se acuerdan que la ecuación del fisióptipo D es Qn más 1 es igual a Dn?

## 01:42:38 – 01:47:38

Es una ecuación temporal que me dice que la salida de instante n más 1 es igual al valor de la entrada ahora, en n. Por lo tanto... Si yo quiero que en n más 1 estas sean las salidas, ¿qué tendría que hacer? Que sean las entradas en el instante n. Con lo cual, esto debería ser d sub 2n, esto debería ser d sub 1n, esto debería ser 1d. Esto debería ser d sub 0n. Entonces, transformé una tabla de verdad temporal en una tabla de verdad, donde tengo las d que necesito poner para que el circuito se comporte como yo quiero.

Y esas d, d sub 2, d sub 1, d sub 0, están calculadas en el mismo instante de tiempo n que las entradas, comillas, de este circuito combinatorio que yo voy a hacer para calcular las d. O sea, voy a tomar las salidas q de flip-flops, le voy a aplicar una función booleana a cada una de ellas y voy a obtener las d. ¿Se entendió? ¿Sí? No. Sí. Exacto. Pero a ver si podemos entender este paso. Si no tenemos este paso, no vamos a ningún lado.

Yo tenía los Q actuales y los Q que quería tener en el siguiente ciclo de reloj. Tenía entonces una tabla de verdad temporal que me decía los valores nuevos de las salidas Q en función de los valores actuales de las salidas Q. Pero eso no sirve para nada porque yo eventualmente lo que necesito son funciones booleanas para terminar eso y las funciones booleanas se calculan mediante circuitos combinatorios que son en el mismo instante de tiempo. Con lo cual, hicimos aparecer la ecuación del free-flop. La ecuación del free-flop tipo D dice que qn más 1 es igual a dn, dn. O sea, que la salida en el instante siguiente es igual a la entrada en el instante actual. Con lo cual, dije que estas salidas q en n más 1 deben ser iguales a las entradas D en el instante N. ¿Para qué?

Para que efectivamente ocurra eso. Si yo coloco D sub 2 en 0, acá, voy a obtener Q sub 2 N más 1 en 0. Porque el fisiótipo D hace eso. Guarda en el flip-flop el valor de la entrada. ¿No? Sencillo. ¿Se entendió? Entonces pasamos de... una tabla de verdad temporal, que tenía el tiempo metido en el medio, a una tabla de verdad donde vinculo estas variables con estas variables. Estos que son, a los efectos de Fischloch, son entradas.

Pero a los efectos de mis ecuaciones booleanas son salidas. ¿Se entiende la diferencia? Las entradas de mis funciones booleanas, ¿qué van a ser? van a ser los valores actuales de la salida de freeflops. Yo con los valores actuales de la salida de freeflops voy a hacer una función booleana que me dé el valor actual de cada entrada de freeflops para lograr que los freeflops evolucionen como yo quiero. ¿Cómo hago esto? Encuentro expresiones algebraicas usando la técnica de Carnot. Todo esto es en N, ¿no? Bien. Vamos a hallar Q2.

Perdón. Vamos a hallar D2 en N. D2 tiene 1 en 0, 1, 0. 0, 1, 0. Tiene un 1 en 1, 0, 1. 1, 0, 1. En 1, 1, 0. 1, 1, 0. Y en 1, 1, 1. 1, 1, 1. ¿OK? Tiene esto y esto.

## 01:47:39 – 01:52:41

Por lo tanto, E sub 2 es igual a Q sub 1, L por Q sub 0 negado más... Q2n, Q0n. Vamos a encontrar ahora el siguiente. Bien. Bien. Esto quiero construir ahora d sub 1n. d sub 1n tiene 1 en 0, 0, 1. En 0, 1, 0. En 0, 1, 1.

0, 1, 1. Y en 1, 1, 0. 1, 1, 0. Vamos a hacer así y así. d sub 1n es igual... a Q2n techo por Q0n más, en realidad, Q1n por Q0n techo. Y finalmente vamos a encontrar la expresión de D0, Precio 0 tiene 1 en 0, 0, 0.

Tiene 1 en 0, 0, 1. Tiene 1 en 1, 1, 0. 1, 1, 0. Y tiene 1 en 1, 1, 1. Mientras así y así. T sub 0 N es igual a Q sub 2 N techo, Q sub 1 N techo, más Q sub 2 N, Q sub 1 N. ¿Se entendió? Bueno, ¿qué queda a continuación? Dibujar el circuito, descolocar los tres flip-flops, colocar las funciones, las AND y las SOURCE en la entrada, cada una de las entradas de ahí y conectar.

No tiene misterio. ¿No? La ventaja que tiene es que tanto Q como Q barra están disponibles a la salida de flip-flop. Tenemos los dos, entonces no hay que usar NOT. ¿Qué? ¿Por qué? ¿Por qué? Porque no depende de 0. ¿Cómo siempre 0? Tampoco, ¿no? Da 1 acá y 1 acá, ¿no?

O sea, si no le re, esto es Q0 no va, va Q2, Q1, Q2, Q1, y acá va Q2 y Q1 negados. ¿No? Es como un XOR, ¿no? Algo parecido a un XOR. Bien. El dibujo lo hacen ustedes, no tienen problema. En general, si quisiéramos hacer un contador genérico, que cuente cualquier cosa, o sea, que cuente, por ejemplo, 0, 3, 4, 2, 7, 6, 1. Cuente así salteado.

¿Cómo lo diseñarían? Se hace esto.

## 01:52:41 – 01:57:39

Se establece para cada una de las combinaciones de salidas, cuál es la salida siguiente que quiero tener. Organizado como tabla de verdad temporal. Usando la ecuación del free flop, logro hacerlo con la tabla de verdad temporal. digamos, no temporal, sino que en el mismo instante de tiempo, aplico Carnot y encuentro las expresiones mínimas en dos niveles para las funciones de entrada. ¿De acuerdo? ¿Sí? Bien. ¿Qué pasaría si quisiera hacer un contador que contara 0, 1, 2, 3, 4.

0, 1, 2, 3, 4. 0, 1, 2, 3, 4. ¿Cómo harían un contador que cuente 0, 1, 2, 3, 4? Primera pregunta, ¿cuántos flip-flops precisan para contar 0, 1, 2, 3, 4? Primera pregunta, antes de esa. ¿Lo pueden hacer con frijol tipo T? ¿Un contador 0, 1, 2, 3, 4, 0, 1, 2, 3, 4? No, ¿por qué? Perfecto, no se puede sacar frijol tipo T por la razón que dijo el compañero. El frijol tipo T solamente cuenta en potencia de dos cosas, o sea, flanco de reloj.

Pero sí lo puedo sacar frijol tipo D. ¿Cómo lo hago? ¿Cómo lo hago? ¿Con cuántos flip-flops tipo D lo puedo hacer? Es fácil. ¿Me alcanza con dos? No. ¿Tres? Sí, porque con tres cuento ocho. Y si yo tengo que contar cinco cosas, contar ocho es más. ¿Qué hago con lo que me sobra? Los que me sobran los puedo aprovechar para optimizar los Carnot usando lo que supongo que en el práctico ya vieron que son los Donquer, que son los X que yo puedo poner en los Carnot porque en realidad, como nunca voy a pasar por el estado o por la salida 1-1-0, perdón, la salida 1-0-1 que es la 5, la 1-1-0 que es la 6 y la 1-1 que es la 7, ¿A qué valor tengo que ir cuando tenga esas entradas en mi lógica booleana?

No me importa, porque nunca voy a pasar por ahí. Entonces, como no voy a pasar por ahí, si la salida, en ese caso, de la función D, la de sub 2, la de sub 1, la de sub 0, da 0, da 1, es exactamente lo mismo, con lo cual coloco una X. Vieron en el práctico las X, ¿no? Las von Kerr. No, bien. Lo van a tener que ver en un momento, entonces. Después lo ven en el práctico. No se preocupen. Recuérdense, entonces, don't care como técnica de optimización adicional para el circuito, para Carnot, que facilita o simplifica más, en realidad.

Simplemente hace eso. Pregunta de contadores. Bien. Vamos entonces a ver, o vamos a hacer una especie de pequeño paréntesis, vamos a ver otro circuito secuencial particular o interesante. Y la clase que viene... va a venir Gustavo, yo no voy a estar, y van a comenzar a ver circuitos secuenciales en forma genérica, como diseñar un circuito secuencial genérico. Pero los circuitos que quiero ver ahora son, en definitiva,

## 01:57:41 – 02:02:41

las memorias RAM. RAM significa Random Access Memory. Otra de esas siglas bien elegidas por la electrónica y la informática. ¿Qué mejor llamarle a una memoria como memoria de acceso aleatorio o randómico? Está bueno, ¿no? O sea, es una memoria que yo accedo y caigo en algún lado. En forma aleatoria me traerá algo. Bien útil.

Una memoria aleatoria es de las cosas más útiles que conozco. Para procesos aleatorios, obviamente, ¿no? Para el resto, cualquier proceso determinístico, una memoria aleatoria es totalmente incompatible. ¿Por qué se llaman así? ¿Por qué se llaman Random Access Memory? Bueno, primero por esa famosa, esa obsesiva búsqueda de las tres letras que tiene esta industria. Lo otro es porque las otras se llamaban ROM y quedaba bueno que más o menos tuviera más o menos las mismas letras. Y entonces alguien dijo, bueno, la R, ¿de qué puede ser la R, R, R? Ah, Access, está bárbaro.

MD Memory, la R, ponle Random. ¿Y Random por qué? Porque en realidad querían diferenciarlo de los primeros tipos de memoria que se construyeron en las computadoras en la década del 50, 40 y 50, que las primeras memorias eran lo que se llaman memorias secuenciales. ¿Cómo se construían? Básicamente se reconstruían, por ejemplo, con un resorte largo, un resorte que se lo hacía recorrer muchos lugares, otros eran en cubetas conteniendo mercurio, y por principios sónicos. O sea, por ejemplo, se colocaba una especie de parlante en uno de los extremos del resorte y se ponía un micrófono en otro extremo del resorte.

En un resorte, la propagación del sonido es más lenta que en el aire. La vibración se va propagando de acuerdo a características del resorte. Y entonces lo que se hacía era básicamente ir codificando los CO2-1 como movimientos del resorte. Ese movimiento se propagaba por el resorte, que era muy largo, llegaba al micrófono, se recuperaba y se volvía a inyectar. Y entonces los bits como que estaban circulando por el resorte. Estaba bueno eso, con el inconveniente que para leer el bit número 399 tenía que dejar pasar los primeros 398 para poder leerlo, porque había que recibirlo en el micrófono y antes de volverlo a meter, lo leía o lo escribía, o lo cambiaba. El acceso de esas memorias era secuencial.

Cuando inventaron memorias que podían acceder directamente al bit que yo quería, o el conjunto de bits que yo quería, sin tener que recorrer secuencialmente el resto, a esas las llamaron RAM. En realidad, tendrían que haberse llamado DAM, por Direct Access Memory, memoria de acceso directo, en contraposición a acceso secuencial. Pero por aquello de que queda más lindo la R, le pusieron RAM. Pero las RAM no tienen nada aleatorio. Son memorias determinísticas, totalmente. Bien, ¿cómo construirían ustedes una memoria RAM? En similitud con las memorias ROM.

¿Las memorias ROM qué son? son un array de bits, un array de 2 a la m palabras de n bits, cuyo contenido es fijo, son ceros o unos. Bueno, si las RAMs son la versión escribible, por decirlo así, o memoria a memoria de las ROM, serán un array de 2 a la m palabras de n bits. ¿Verdad? O sea, se ve una caja negra que tiene

## 02:02:47 – 02:07:47

los n bits de salida y tiene los m bits de entrada. Dos a la m palabras de n bits. Por supuesto, ustedes ya saben que además de esto van a tener, igual que las ROM, el chip select, van a tener el output enable y ahora van a tener otra cosa estas memorias que enseguida vamos a ver. Si son memorias, memorias, ¿cómo puedo construirlas? ¿En base a qué? a flip-flops. Por ejemplo, ¿cuáles? Y dijimos el otro día que el flip-flop tipo D era el que almacenaba un bit.

Con lo cual, con un array de arrays, por decirlo así, de flip-flops tipo D, o sea, con una matriz de flip-flops tipo D, yo puedo construir una memoria tipo RAM. O sea, un array de palabras que se pueden escribir y se pueden leer. Entonces, Para construir realmente una memoria, tengo dos chances. O coloco... o coloco N entradas y N salidas para poder escribir los valores en las entradas que quiero guardar en los flip-flops y leerlos desde las salidas, D. O si quiero ahorrarme patitas en el circuito integrado, que eso históricamente siempre fue un problema, y quiero usar solamente...

Entradas bidireccionales, o sea que pueden ser entrada o salida. ¿Qué tengo que agregarle a esta memoria? Tengo que agregarle una entrada adicional que le diga si la operación que quiero hacer es leer o escribir. La entrada típicamente se llama W barra R negado o R barra, que es read, write negado. Si esa entrada está en 1, quiero escribir. Si esa entrada está en 0, quiero leer. ¿Se entiende? Entonces, la manera más directa de construir estas memorias es a través de, como dijimos, flip-flops.

Una matriz de flip-flops. A partir de las direcciones, muy parecido a lo que hicimos en el circuito, ¿se acuerdan? Pusimos un decodificador con todas las entradas A, Esto elegía una cierta fila. En este caso va a ser una fila de fiflops. Va a ser un conjunto de n fiflops, los correspondientes a la palabra 2, perdón, a la iésima palabra. Acá va a ser la... Acá va a estar la 2 a la m-1, acá va a estar la 0 y acá va a estar la i.

Bueno, en uno de los bits de acá, ¿qué voy a hacer con esto? Voy a colocarle un flip-flop. Esta entrada va a estar en el clock enable del flip-flop, con lo cual... Estas memorias también van a requerir de un clock. Porque si la construyo con flip-flops,

## 02:07:48 – 02:12:56

van a precisar un clock que le diga en qué momento tienen que considerar la entrada para escribir. Esto va a estar el clock general del flip-flop. Bien, y si tuviera una sola entrada-salida, o sea, tuviera un bit de entrada-salida que determina, en función del rewrite, determina si escribo o si leo. ¿Cómo harían ustedes la conexión de la entrada D del flip-flop y la salida Q del flip-flop a esa patita D en el caso que fuera direccional? Si es, como en este caso, tiene entradas independientes, bueno, conecto la entrada D, va a las E y la salida Q va con un or, con un inmenso or, que pasa además por un AND, porque tendría que elegir la salida D.

Acá tendría un AND. También con el selector para poder elegir el Q que corresponde. Y eso iría a un OR igual que la ROM y tendría la salida. Entonces, si es con entradas y salidas independientes, es relativamente fácil hacer esto. Ahora, si tenemos entradas y salidas comunes en el mismo lugar. O sea, si acá tenemos esto, va al de sub jota. ¿Cómo podemos conectar esto para que quede bien? A nivel de entrada, podríamos hacerlo más elaborado, pero algo directo.

La entrada del free flop, ¿a dónde tiene que ir conectado? Y la entrada del free flop no molesta porque en realidad siempre es entrada, con lo cual yo puedo conectar la entrada del free flop directo a la entrada-salida D. Porque en realidad, cuando esté funcionando como entrada, va a poner un valor en D. Y cuando esté funcionando como salida, también. Después vamos a ver que puede generarme un problemita y tengo que hacer algo para evitarlo. Pero en principio podría ponerlo directo. ¿Y qué hago con la salida?

En realidad, esta salida tendría que pasar por el oro ese que dijimos de todas las salidas y iría también a

## 02:12:56 – 02:17:58

este d. Si lo conectara así, ¿qué problema tendría? ¿A alguien se le ocurre qué problema tendría si yo conecto esto así? El problema lo tendría cuando estoy en el modo lectura y viniera un flanco de reloj en el tráiler de clock. Estoy leyendo Eventualmente... Perdón, no. No es cuando estoy... Cuando estoy... Cuando estoy escribiendo. ¿Qué pasaría cuando estoy escribiendo? Cuando estoy escribiendo en la memoria, el d sub j se comporta como entrada o como salida?

Como entrada. Está conectado a la entrada del flip-flop, hasta ahí no hay problema. Pero, ¿qué pasa? Está la salida del OR. Con lo cual, tengo un problema. Porque a la salida del OR, esto es nivel lógico, es una salida que la conecto a algo que también está en un nivel lógico que está intentando colocar un valor. Esto es una entrada y esto es una salida que chocan en un punto. Como es una entrada del circuito, quiere decir que algo de afuera del circuito de la RAM estaría intentando poner un valor lógico En ese lugar.

Si yo a su vez tengo esa OR, por más que no esté seleccionado esto, y por más lo que le importa, esto va a ser 0 o 1 lógico. Con lo cual, ahí tengo un problema. ¿Cómo resuelvo el problema? ¿Qué? ¿Qué? Uso el DVR. ¿Y cómo uso el DVR? Estoy de acuerdo. Uso el DVR justamente para eso está. Hasta ahora no habíamos usado el DVR, o sea que obviamente para algo sirve.

¿Para qué sirve el DVR? ¿Qué problema tengo que evitar? El problema que tengo que evitar es cuándo. estoy en modo escritura, la salida de ese OR no puede estar en el estado lógico. Entonces, ¿en qué estado tendría que estar? ¿Tendríamos que usar qué? El tercer estado. Tendríamos que usar un tree state. Entonces, en realidad, lo que yo hago es algo así como... Tengo el free-flop.

Tengo el selector. Tengo la entrada D. Aquí lo hago pasar por el OR. O sea, ese OR está en algún lado. Haciendo el OR de todas las salidas correspondientes al mismo bit. Y aquí lo hago pasar... por lo que se llama un buffer tree state, que es una función identidad que tiene implementado la lógica tercer estado. Es lo mismo que pensar que la salida de esta OR tiene tercer estado. Normalmente se dibuja así. Esto es el D sub j, que lo conecto a la entrada D.

¿Y qué pongo acá?

## 02:17:58 – 02:20:10

Acá lo que pongo es una lógica que sea el AND entre el opus de Nebel, que sí tiene la RAM también, con el... Necesito que cuando estoy escribiendo, esto esté en qué estado. Esto es habilitado, ¿no? O sea, cuando estoy escribiendo, o sea, en el write, tengo que lograr que esta salida esté en tercer estado. Quiere decir que esto tiene que estar en qué, en 0 o en 1. Esta entrada, que es la habilitación de salida, tiene que estar en 0. ¿No? Cuando open enable está en 0, OK, logro el 0, conseguí el efecto. Y ahora necesito que esté en 0 también cuando estoy en write.

Quiere decir que tengo que usar el negado de read, write read. Entonces, manejando la salida de la lógica esa, esa OR, pasándola por un buffer de tercer estado, que esté controlado por el output enable general y esté controlado por la señal de rewrite, logra evitar que haya un cortocircuito. Porque cuando esté en modo escritura, quiere decir que quiero escribir en el feedflop, la salida del feedflop va a estar desconectada de... la entrada D. Y cuando esté en el modo read, voy a conectar la salida del FIFLOC a través de la OR a la salida D, siempre y cuando, por supuesto, tenga OPU de nivel habilitado.

Si no, también me voy a dejar la salida flotando. ¿Preguntas? Bueno, siguen ustedes el viernes. Nosotros nos vemos el lunes que viene.
