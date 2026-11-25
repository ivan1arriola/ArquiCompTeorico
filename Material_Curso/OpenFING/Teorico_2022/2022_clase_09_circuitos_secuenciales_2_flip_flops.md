---
id: "T04_2022_clase_09_circuitos_secuenciales_2_flip_flops"
curso: "Arquitectura de Computadoras"
categoria: "por_tema"
tema_codigo: "T04"
tema: "Circuitos secuenciales, flip-flops, contadores y memorias RAM"
tipo: "teorico_2022"
anio: 2022
numero: 9
titulo: "Clase 09: Circuitos secuenciales II y flip-flops"
duracion: "02:17:27"
fragmentos: 28
subtitulos: 1804
palabras: 12329
fuente_vtt: "OpenFING/Teorico_2022/vtt_originales/2022_clase_09_circuitos_secuenciales_2_flip_flops.vtt"
archivo_jsonl: "OpenFING/Teorico_2022/2022_clase_09_circuitos_secuenciales_2_flip_flops_fragmentos.jsonl"
fuente_drive: "https://drive.google.com/file/d/1NB8HxgQL_5RCyMEAPOKRWwQ9ro8tHT6-/view"
---

# Clase 09: Circuitos secuenciales II y flip-flops (2022)

- **Tema:** T04 — Circuitos secuenciales, flip-flops, contadores y memorias RAM
- **Tipo:** Clase teórica (2022) | **Año:** 2022 | **Duración:** `02:17:27` | **Fragmentos:** 28 | **Palabras:** 12329
- **VTT original:** `OpenFING/Teorico_2022/vtt_originales/2022_clase_09_circuitos_secuenciales_2_flip_flops.vtt` | **JSONL RAG:** `OpenFING/Teorico_2022/2022_clase_09_circuitos_secuenciales_2_flip_flops_fragmentos.jsonl`

> **Nota para agentes de IA:** Transcripción automática depurada en párrafos sin invención ni corrección académica del texto hablado. Contrastar términos técnicos contra `02_Apuntes_Teoricos/` y citar `id` + marca temporal.

## Índice de bloques (5 min)

| Bloque | Rango | Palabras | Inicio texto |
|---:|---|---:|---|
| `p001` | `00:00:02 – 00:05:01` | 419 | Hoy vamos a seguir con el tema que comenzamos los otros días con esta nueva... |
| `p002` | `00:05:03 – 00:10:06` | 524 | de T del free-flop tipo T. Por ahora la salida Q' no la vamos a conectar. Y... |
| `p003` | `00:10:08 – 00:15:09` | 524 | Y razonando en forma totalmente análoga, que es lo que hizo el compañero rá... |
| `p004` | `00:15:10 – 00:19:53` | 371 | y va a seguir en 0 hasta que haya una nueva transición, nuevo flanco ascend... |
| `p005` | `00:20:12 – 00:25:09` | 415 | ¿Quedó claro cómo se hizo esto? ¿Sí? Entonces, a partir de este FIFLOP, que... |
| `p006` | `00:25:16 – 00:30:12` | 443 | y vamos a usar freeflops tipo D. Bien, lo primero que tendríamos que explic... |
| `p007` | `00:30:32 – 00:35:32` | 494 | ¿Qué propiedad tiene el código Gray? Interesante. Por la forma que está con... |
| `p008` | `00:35:34 – 00:40:34` | 354 | Y por ahora sabemos que son de tipo D, por lo tanto tienen un clock y acá v... |
| `p009` | `00:40:34 – 00:45:33` | 343 | el valor que deberían tener las salidas en instante de tiempo siguiente, n ... |
| `p010` | `00:45:34 – 00:50:17` | 543 | están todas tomadas en el mismo instante del tiempo n. Tanto las d como las... |
| `p011` | `00:51:03 – 00:56:08` | 413 | Bien, ahí tengo las... Y ordenemos la tabla. Los dos primeros son iguales, ... |
| `p012` | `00:56:08 – 01:01:08` | 435 | QN más 1 es igual a D en N. O sea, lo que aparece en la salida en instante ... |
| `p013` | `01:01:09 – 01:06:08` | 460 | el uno que nos estaba quedando solito ahí, lo hubiéramos hecho con uno de d... |
| `p014` | `01:06:15 – 01:11:17` | 329 | Tiene a Q1 negado. Y tiene a Q0 negado. Y después hice T0, que es un poquit... |
| `p015` | `01:11:17 – 01:16:20` | 536 | vos tenés que sincronizar todo con el reloj, que además tiene que ser el re... |
| `p016` | `01:16:20 – 01:21:21` | 612 | material, el sonido en el mercurio se propaga mucho más lento. Y el princip... |
| `p017` | `01:21:21 – 01:26:22` | 400 | Esas memorias RAM construidas en base a arreglos de flip-flops tipo T se de... |
| `p018` | `01:26:22 – 01:30:53` | 365 | Vamos a ponerlo ya directamente D. Tienen el output enable. Pueden tener un... |
| `p019` | `01:31:24 – 01:36:25` | 343 | ¿Qué se les ocurre a ustedes hacer? Cuchillo de apuestas. Primero, ¿cómo or... |
| `p020` | `01:36:26 – 01:41:28` | 334 | De alguna forma. Yo podría haber usado. la lógica de selección del decodifi... |
| `p021` | `01:41:30 – 01:46:33` | 537 | ¿RW? ¿RW? O sea, te voy a decir que acá va directamente RW. Vamos a ver. ¿P... |
| `p022` | `01:46:34 – 01:51:35` | 471 | Tengo dos salidas enfrentadas. ¿Se acuerdan qué? Si estaba en el mismo esta... |
| `p023` | `01:51:36 – 01:56:35` | 560 | Se llaman Static RAM porque hay otras que se llaman... ...Dynamic RAM. En r... |
| `p024` | `01:56:36 – 02:01:39` | 568 | perjudica la frecuencia de trabajo del transistor y, por tanto, del integra... |
| `p025` | `02:01:40 – 02:06:40` | 357 | Me alcanza con leerlas porque ellas auto, digamos, recargan cada vez que la... |
| `p026` | `02:06:48 – 02:11:51` | 491 | La ventaja que tiene esta organización es que refresca por columnas. O sea,... |
| `p027` | `02:11:53 – 02:16:53` | 614 | Velocidad de datos doble. Son memorias dinámicas sincrónicas. que son del d... |
| `p028` | `02:16:53 – 02:17:27` | 74 | ¿Que pierda confiación? No, no, no, porque me dice. ¿Qué le dice? Sí, sí, y... |

---
## 00:00:02 – 00:05:01

Hoy vamos a seguir con el tema que comenzamos los otros días con esta nueva categoría de circuitos, los circuitos secuenciales, que a diferencia de los circuitos combinatorios donde, como ya vimos, las salidas estaban determinadas en todo momento por el valor en ese momento de las entradas, los circuitos secuenciales vimos que no alcanza con conocer el valor actual de las entradas para determinar el valor de las salidas y se necesita también otra variable, esa variable es lo que pasó antes, es la historia, el tiempo, como quieran concebir. El otro día vimos un caso particular de circuitos secuenciales, el circuito secuencial más simple que hay, que es el flip-flop.

Vimos distintos tipos de flip-flops. El flip-flop RS, el reset set, el flip-flop D, el flip-flop T y finalmente el JK, que recibía el apodo de flip-flop Q, universal. ¿Por qué? Porque a partir de él se puede construir todos los demás. Bien, hoy vamos a continuar con esa aproximación al mundo de los circuitos secuenciales y vamos a ver otro tipo de circuitos secuenciales que son los contadores. ¿Qué tienen de particular los contadores?

es que las salidas no dependen de ninguna entrada porque no tienen entradas. Solamente dependen del tiempo. Ese tiempo que dijimos nosotros vamos a considerar en forma discreta, medido en períodos de una fuente de sincronismo llamada reloj. Ahí tenemos el periodo n, n más 1, n más 12, así considerando los distintos instantes del tiempo como cuántos periodos pasaron desde que sucedió el evento anterior hasta que sucede el nuevo evento. Y los contadores, entonces, son otro caso particular, son un caso particular de circuitos secuenciales porque no tienen entradas y por tanto su forma de diseño, su metodología para construirlos, tiene ciertas particularidades y se simplifica respecto a lo que vamos a ver en la próxima clase, es la metodología más genérica de construcción, de diseño de circuitos secuenciales que tengan tanto entradas como dependencia con el tiempo.

Los contadores, como su nombre lo dice, ¿qué hacen? Cuentan. Entonces, vamos a comenzar con uno de los contadores más sencillos que vamos a ver, que es un contador binario con flip-flops tipo T. Este es un contador muy sencillo de construir y que consiste, vamos a hacer por ejemplo un ejemplo para 3 bits. Vamos a construir este contador con 3 freeflops tipo T. Vamos a tener tres contadores. Unas entradas T, todas las vamos a conectar a la fuente de alimentación para que signifique un 1 lógico a la entrada

## 00:05:03 – 00:10:06

de T del free-flop tipo T. Por ahora la salida Q' no la vamos a conectar. Y la entrada de Clock la vamos a conectar a la salida Q de la anterior. Vamos a llamar que esto es Q0. Vamos a decir que esto es Q1. y que esto es Q2. Entonces, un circuito muy sencillo. Tres Free Flops tipo T. Las entradas T conectadas al 1 lógico, a la fuente de alimentación, para que signifique una entrada en 1.

A la entrada de clock del primer free-flop va a entrar el clock de entrada, que puede ser el clock del sistema u otra señal que yo quiera contar. No tiene por qué ser clock estrictamente hablando, el clock del sincronismo, sino que es cualquier cosa que yo quiera contar. Y luego están conectados como en cascada la salida Q. Del primero con la entrada clock del segundo, la salida Q del segundo con la entrada clock del tercero. Y si hubiera más, seguían así. La salida Q con la entrada clock del siguiente. Para ver cómo se comporta este circuito, vamos a hacer un diagrama en el tiempo.

De lo que sucede con... A partir de la entrada... A partir de la entrada Clock In ¿Qué sucede con Q0? ¿Qué sucede con Q1? ¿Y qué sucede con Q2? Y vamos a suponer que todos están en cero hasta que viene el cambio de 0 a 1 de la entrada Clock In.

O sea, estoy parado en el momento en que Clock In cambia de 0 a 1 y estoy asumiendo, para comenzar mi análisis, que en ese momento todas tres salidas están en 0. Y vamos a empezar a analizar a partir de ahí. ¿Ok? Bien. Dado que T, la entrada T del primer Free Flop, donde entra Clock In, está conectado a fuente, al 1. ¿Qué va a suceder con la salida Q en el momento que aparezca el flanco ascendente? Por el dibujito, el Clock es por flanco y es ascendente. O sea, cuando Clock In cambie de 0 a 1, ¿qué va a ocurrir?

De acuerdo a la tabla de verdad del Free Flop tipo T, ¿qué sucede? Estoy en el primer Free Flop. Vamos, de a poco. Primer Free Flop, ¿qué sucede? Cambia, ¿no? Porque la tabla del Free Flop tipo T decía que si T estaba en 1... Lo que hace la salida cada vez que aparece un flanco ascendente es cambiar. Como está en 0, cambia a 1. Perfecto. Pasa acá. Ahora bien, esto que es Q0, que es la que está acá, es la entrada clock del segundo flip-flop.

¿Verdad? ¿Y qué va a estar viendo el segundo flip-flop en su entrada de reloj? Una transición de 0 a 1, un flanco ascendente. Por lo tanto, ¿qué va a suceder con la salida del segundo flip-flop aplicando la tabla de verdad de este flip-flop que también tiene su entrada en 1? Lo mismo, va a cambiar. Como está en 0, lo que va a suceder es que todo va a cambiar totalmente. va a cambiar a 1 porque esto genera un flanco, esto genera un flanco.

## 00:10:08 – 00:15:09

Y razonando en forma totalmente análoga, que es lo que hizo el compañero rápidamente y ya adelantó en el final de la película, es que el Tarsalfi flop también ve en su entrada de reloj un flanco generado por la transición de 0 a 1 de la salida Q1 y por tanto aplicando la tala de verdad también cambia del valor que tiene Bueno, vamos a ver después entonces cuando suceden los siguientes flancos que pasan. Vamos a dibujar primero todos los casos y vamos a... ¿Qué va a pasar con la salida Q0 durante todo el ciclo de la entrada Clock In? Se va a mantener en 1 porque lo único que hace Clock In es en el medio del ciclo del período pasar a 0.

0 no es nada, no significa nada para esa salida. Entonces hasta aquí va a quedarse en 1. Pero cuando aparezca un nuevo flanco, transición de 0 a 1, flanco ascendente, en la entrada del reloj del primer Free Flop provocada por ese cambio entre 0 y 1 de Clock In, ¿qué va a suceder? va a cambiar de nuevo. Ahora como estaba en 1 va a cambiar a 0 y va a quedar en 0 ¿hasta cuándo? hasta que haya una nueva transición de la entrada Clock In y ahí ¿qué va a suceder?

va a cambiar de nuevo a 1 y se va a mantener hasta que haya una nueva transición ascendente de Clock In y va a pasar de 1 a 0 y va a quedar en 0 hasta que haya una nueva transición que va a pasar a 1 y así. Bien, analicemos qué pasa con Q1 cuando viene esta segunda transición de Clock In. Esta transición de Clock In, dijimos, genera una transición de Q0 de 1 a 0. ¿Afecta a Q1? No, porque no hay ningún flanco ascendente en la entrada de Clock de Q1. Con lo cual, Q1 acá sigue en 1. Cuando llega el tercer flanco ascendente de Clock In, cambia de 0 a 1 Q0.

Ahí sí, esto es... un flanco ascendente a los efectos de la entrada clock del segundo flip-flop y entonces ¿qué sucede? cambia de 1 a 0 y se quedará ahí ¿hasta cuándo? bueno Al cuarto flanco ascendente, Q0 cambia de 1 a 0, con lo cual no afecta a nada, entonces va a seguir en 0. Pero al siguiente, Q0 cambia de vuelta de 0 a 1, por lo cual Q1 sí se va a ver afectado, va a haber un flanco y ahí va a subir a 1. ¿Qué pasa con Q2? Q2...

Vamos a tener que alargar un poquito esto para... agregar alguno más. Bien, Q2 va a permanecer en el uno este que se llegó cuando aparece el primer flanco de... clock in y estaban todas en 0 y va a quedarse ahí hasta que vea un flanco ascendente en la entrada de clock, de su entrada de clock que corresponde a un flanco ascendente en Q1 y eso recién ocurre acá con lo cual hasta ese momento va a estar en 1 y aquí va a cambiar a 0

## 00:15:10 – 00:19:53

y va a seguir en 0 hasta que haya una nueva transición, nuevo flanco ascendente de Q1. Este Q0, le agregué un par más, aquí va a pasar a 0, va a quedar en 0, aquí va a subir a 1 y esto va a generar un nuevo flanco ascendente que hace que Q2 baje y acá no afecta en nada porque no hay ningún flaco ascendente. Esto lo podemos seguir. Después vamos a seguir agregando análisis, pero en realidad ya podemos visualizar qué es lo que está pasando con este circuito. Vamos a mirar en este periodo de tiempo, o sea, vamos a mirar ahora hacia abajo.

Y vamos a escribir los valores que tienen Q2, Q1 y Q0. Durante el primer ciclo que estamos analizando, ¿cuánto vale? 1, 1, 1. ¿En este cuánto vale? 1, 1, 0. 1, 1, 0. ¿En este cuánto vale? 1, 0, 1. En este, ¿cuánto vale? 1, 0, 0. En este, 0, 1, 1.

En este, 0, 1, 0. Y en este, 0, 1, 0. Cero, uno. Faltaba uno, yo no había. Así que, ya que estamos, lo hacemos. Ya. Estamos faltando solo. ¿Qué? ¿Dónde? Esta. O sea, seguiste la función con una flecha.

ah perdón agregamos uno más y entonces tenemos que en este de acá en esta transición este va a cambiar a cero este se va a quedar en cero y este se va a quedar en cero con lo cual en este tenemos cero cero cero y 000 es la misma condición de partida porque si acá lo ponemos en forma explícita tenemos 000 para Q2, Q1 y Q0. Bien, ¿qué hace este circuito? Una cuenta regresiva que arranca 7, 6, 5, 4, 3, 2, 1, 0. 7, 6, 5, y así.

Es una cuenta regresiva cíclica. La mayoría de los contadores son cíclicos. O este, por lo menos. Los más fáciles de diseñar son cíclicos. O sea, están continuamente contando. Y cuando llegan, digamos, a la cantidad que van a contar, empiezan de vuelta. Y pueden ser ascendentes o descendentes. En este caso, tenemos que se nos dio que construimos un contador descendente.

Sí. Si consideras la negación, o sea, consideras como salida de la cubarra, te queda ascendente.

## 00:20:12 – 00:25:09

¿Quedó claro cómo se hizo esto? ¿Sí? Entonces, a partir de este FIFLOP, que parecía no ser muy útil para mucha cosa, ¿no? Porque funcionó muy aburrido, o sea, lo único que hacía era o no cambiaba o cambiaba. No se podía usar para mencionar nada, ¿no? Bueno, pero tiene una aplicación bastante interesante para la construcción de contadores en forma sencilla. Fíjense en que, por la forma en que es la tabla de verdad del flip-flop tipo T, cuando T vale 1, la salida cambia en cada flanco de reloj.

Con lo cual, genera flancos en la salida con un periodo como comparado con el periodo de la entrada del reloj. Doble. O sea, la velocidad, la frecuencia de cambio de la salida es la mitad de la frecuencia de cambio de la entrada. Se dice que el flip flop tipo T conectado con su entrada en 1 es un divisor de frecuencias. Divide por 2. Y un contador binario Es un divisor de frecuencias, módulo, la cantidad que cuenta. O sea, en este caso, Q2, ¿qué frecuencia va a tener respecto a clock in?

8 veces menos. Si clock in es, no sé, 80 Hz, Q2 es 10 Hz. divide por 8 la frecuencia que le ingresa al contador. A su vez, Q1 divide entre 4, Q0 divide entre 2. Como es un contador binario, divide siempre en potencia de 2 cada uno de los contadores. Entonces tenemos que esto también sirve como divisor de frecuencias. Bien, ¿se entendió? Bien. Ahora, Los contadores binarios están muy lindos, está bien, me gustan.

Son sencillos de hacer, como este. Pero no cubren todas las posibles necesidades de contar cosas que podemos llegar a encontrarnos. En particular, sabemos que a nosotros los humanos nos cuesta contar, por ejemplo, de a 10. O múltiplos de 10 o cosas que tengan que ver con la base decimal más que con la base 2. o eventualmente contar usando sistemas de numeración distintos, que sean ni siquiera los sistemas conocidos, podría inventar sistemas de numeración. Y crear contar, por ejemplo, no sé, de a 7 en ciertos códigos que se me ocurran.

Para eso vamos a ver una metodología también para diseñar contadores genéricos, o sea, que cuenten lo que yo quiera contar y cuánto quiera contar en base a Free Flops tipo D. Y para eso vamos a ver un ejemplo de un contador gray de... no escribe nada esto... vamos a hacerlo de 4 bits y hasta 10

## 00:25:16 – 00:30:12

y vamos a usar freeflops tipo D. Bien, lo primero que tendríamos que explicar es qué es un contador Gray. En general un contador gray es un contador que cuenta en código gray. Código gray es un sistema de codificación especial que se usa, que tiene una propiedad interesante de simetría. Y por eso es que es bastante utilizado. Nosotros le vamos a romper un poquito la simetría porque la simetría del código gray también es potencia de 2 y nosotros lo vamos a contar hasta 10.

Pero bueno, le vamos a usar como base esa simetría. Entonces, primero empecemos por el código GRAY. El código GRAY es un código que se construye de la siguiente manera. Arranca con el código GRAY de un bit. El código GRAY de un bit es muy sencillo. Es 0, 1. ¿Ok? Para extender el código gray de un bit a un código gray de dos bits, lo que hago es espejar lo que ya tengo.

Ya pongo un 1 y un 0 y le agrego un 1 adelante y le agrego un 0 a lo que ya tenía. O sea, del 0 a 1, que era mi código inicial de 1 bit. Para construir el de 2, espejo y le agrego un 0 adelante de los primeros dos que yo ya tenía y un 1 adelante de los nuevos dos que agregué. Para construir el código gray de 3 bits. Espejo lo que tengo, todo lo que tengo. ¿Y qué les parece que voy a hacer ahora? Agrego 0 en los 4 iniciales que tenía y agrego 1 en los 4 nuevos que agregué. 4 bits. Voy a, de vuelta, aplicar el mismo criterio. Voy a espejar, hacer una asimetría espejo y agregar un 0 y un 1.

La asimetría, entonces, lo que hago es 0, 1, 1, 0, 0, 1, 1, 0. 0 0 1 1 1 1 0 0 y todos unos 1 1 1 1 0 0 0 0 a esto les agregó un 1 y a esto les agregó un 0 Entonces, este me va a representar el 0. Este me va a representar el 1. Este me va a representar el 2.

Este me va a representar el 3. Este va a ser el 4. Este va a ser el 5. Este va a ser el 6. Este va a ser el 7. Este va a ser el 8. Este va a ser el 9. Este va a ser el 10. Siempre estoy escribiendo en base decimal acá. Este va a ser el 11. Este va a ser el 12. Este el 13.

Este el 14. Y este es el 15.

## 00:30:32 – 00:35:32

¿Qué propiedad tiene el código Gray? Interesante. Por la forma que está construido, termina siendo. Si uno mira dos códigos cualquiera, cambia un solo bit. Exactamente. Entre dos códigos cualquiera del código Gray, hay solamente un bit de cambio. ¿A qué les hace acuerdo esto de algo que ya vimos hace unas clases? Que usa una numeración parecida. Los mapas de Carnot usan una numeración parecida de sus filas y columnas. De hecho, numeran en código gray. Bien, esa propiedad de simetría, esa propiedad que le lleva a tener la característica de cambiar un solo bit entre un código y el siguiente, es una propiedad interesante y que puede tener distintas aplicaciones.

También el código es cíclico. O sea, fíjense en que el 15 tiene un bit de diferencia con el 0. O sea que podríamos construir un contador cíclico que sea su B cíclico en el propio código Gray, o sea que cumpla todas las características, pero bueno, como vamos a matar dos pajas de un tiro, vamos a hacer uno que no cuente binario, que no cuente una potencia de 2, que además cuente en código Gray, vamos a contar entre 0 y 9. Vamos a contar 10 cosas. Y por lo tanto vamos a considerar esto hasta acá. Por supuesto, el 9 no va a ser, digamos, adjunto al 0 porque va a cambiar varios bits.

O sea, ahí estoy rompiendo un poco el código gray. Aclaro por las dudas, aquellos que sean muy puristas del código gray podrían quejarse que estoy haciendo algo que no está bien. Pero es porque, bueno, ya aprovechamos y hacemos un contador que cuente cualquier cosa. Entonces, el objetivo que vamos a tener ahora es Construir un contador que cuente hasta 10 cosas, o sea, 10 flancos de entrada, de la señal de entrada que yo tenga. La señal de entrada siempre va en el reloj del primer free flop. Y lo voy a construir con free flops tipo D. Y acá la aproximación va a ser distinta. En el contador anterior yo les dibujé cuál es el circuito y después analizamos que efectivamente ese circuito cumplía con la propiedad de ser un contador.

Ahora vamos a tratar de hacer la síntesis del contador, hacer el diseño. Y bueno, vamos a ver. Para empezar, ¿cuántos flip flops tipo D piensan ustedes que se van a precisar para este contador que quiero construir? 4. Porque bueno, voy a tener un código binario que tiene 4 bits y por lo tanto parece razonable en principio que yo necesite 4 flip flops para poder construir el contador y que de alguna manera La cuenta, ¿dónde va a ser llevada? ¿Quién me va a dar la cuenta?

Los valores de esa cuenta. Las salidas de los flip-flops. Los Q de los flip-flops me van a dar, de alguna manera, esa cuenta. Entonces, en principio, yo voy a tener... Cuatro flip-flops, que va a ser Q0, Q1, Q2 y Q3.

## 00:35:34 – 00:40:34

Y por ahora sabemos que son de tipo D, por lo tanto tienen un clock y acá va a estar el clocking. Y por ahora es lo único que sabemos. Qbar por ahora no lo voy a conectar, pero sí lo voy a dibujar. Después vamos a ver cómo es. ¿Qué hacemos con Qbar? Por ahora tenemos esto. Bien. ¿Qué es lo otro que sé? ¿Qué es lo otro que tengo como dato? Tengo como dato como quiero que cuente. O sea, esto de acá es un dato.

Entonces, yo quiero que de 0, 0, 0, 0 pase a dónde? A 0001. Que de 0001 pase a dónde? A 0011. Que de 0011 pase a dónde? 0010. Que de 0010 pase a... 0 1 1 0 de 0 1 1 0 pase a 0 1 1 1 que de 0 1 1 1 pase a 0 1 0 1 que de 0 1 0 1 pase a dónde a 0 1 0 0 Que de 0, 1, 0, 0 pase a dónde?

A 1, 1, 0, 0. Y que de 1, 1, 0, 0 pase a 1, 1, 0, 1. Y de 1, 1, 0, 1 pase de nuevo a 0, 0, 0, 0. Porque quiero que sea cíclico. Quiero que... Capaz que no lo dije en forma expresa, pero cíclico. Entonces, sabemos que vamos a usar cuatro flip-flops tipo D y sabemos... ¿Cómo quiero que cuente? Quiero que cuente en forma cíclica y que utilice un código grey y que cuente 10 códigos en forma cíclica. Y entonces construí de dónde a dónde voy usando el código grey que establecí acá.

Ahora bien, Esto, en definitiva, ¿qué es? Es Q3 en n, Q2 en n, Q1 en n y Q0 en n, ¿verdad? El instante n del tiempo está acá y yo quiero que el instante n más 1 del tiempo esté acá para cada una de las velocidades. Por lo tanto, esto es Q2n más 1, Q3, Q2n más 1, Q1n más 1, Q0n más 1. Bien. la relación que hay entre las salidas en un cierto instante del tiempo n y

## 00:40:34 – 00:45:33

el valor que deberían tener las salidas en instante de tiempo siguiente, n más 1. Y para lograr que eso ocurra, si yo logro que eso ocurra, si yo logro que en instante de n más 1 se cumplan esas relaciones que acabo de escribir en el pizarrón, ¿qué tendré? Tendré mi contador. Si para cada una de esas filas yo logro que dado una cierta combinación, la 0, 1, 1, 0, las salidas en instante n, consigo que en n más 1 sea 0, 1, 1, 1, y eso lo repito, esa característica, esa propiedad, la repito para cada una de las posibles salidas, habré construido mi contador grade. Ahora bien, ¿cómo logro hacer eso? ¿Cómo logro que un flip-flop tipo D tenga en n más 1 una salida que yo quiero?

La ecuación del flip-flop. Exacto. ¿Cuál era la ecuación del flip-flop? La más simple de todas. Exacto. ¿Qn más 1 qué es? Esa es la tabla de verdad. Lo que acabo de decir al compañero. El compañero dijo si es 0 es 0, si es 1 es 1. Esa es la tabla de verdad. El compañero dijo la ecuación, pero no se acordó de la ecuación. Bueno, a ver.

0, 0, 1, 1. No. No. No. q sub n más 1 no es q sub n como dijeron por allí es d sub n como dijeron por aquí entonces aplicando la ecuación que dice q n más 1 es d sub n qué sucede voy a tener esto voy a tener que yo necesito a partir de q3n q2n q1n q0n puedo tener o mejor dicho si yo logro que pase esto Entonces voy a poder construir el contador.

Simplemente lo que hice fue escribir esto mismo que estaba acá, solamente que estas columnas le llamé d en vez de qn más 1. O sea, le llamé d en n en vez de qn más 1. Apliqué la ecuación del flip-flop. Haber aplicado la ecuación del flip-flop tiene una ventaja. Porque ahora ¿qué tengo? Tengo una relación entre variables que

## 00:45:34 – 00:50:17

están todas tomadas en el mismo instante del tiempo n. Tanto las d como las q están en n. Antes tenía una relación entre las q en n y las q en n más 1. O sea, tenía el tiempo jugando allí. Al aplicar la ecuación del free flop, saqué el tiempo. Porque ahora, aquella tablita que está allá, es toda evaluada en el tiempo n. Es en el mismo instante del tiempo. Y entonces, ¿qué puedo hacer? ¿Qué puedo pensar? dado que esto todo en el mismo instante de tiempo el tiempo no influye y si el tiempo no influye es como si fuera un circuito combinatorio por lo cual yo puedo encontrar una expresión algebraica que vincule cada una de las d con las cuatro q correspondientes porque fíjense en que las tablas de verdad para hacer circuitos combinatorios y expresiones algebraicas con Carnot y con todo eso, necesitan estar tomadas en el mismo instante de tiempo, si no tengo un lío.

Porque yo no puedo poner el t en el Carnot. Necesito poner variables que estén todas en el mismo instante de tiempo. Entonces, aquello que tengo ¿Se parece bastante a qué esa tabla, la segunda que construí? ¿A qué se parece bastante? Le falta alguna cosita, pero se parece bastante a qué. ¿A nadie se le ocurre? ¿No le suena eso? ¿No lo han visto antes? ¿No lo han visto antes? Combinatorios vimos hace tres clases, tampoco fue el año pasado, ¿no?

O sea, no se me hubiera olvidado así. Todavía no hubo parciales, no hubo nada, así que... Una tabla de verdad. En realidad, cuatro tablas de verdad, ¿no? O sea, una tabla de verdad por cada una de las D. Se parece a una tabla de verdad. ¿Para qué sea una tabla de verdad? ¿Qué le falta? Le falta primero... poner orden, porque está desordenada. Las tablas de verdad se acuerdan que arrancan en un orden binario, digamos, ¿no? O sea, está desordenado. Hay que poner orden.

Y también es que ¿cuántas filas tiene esta tabla? 10. ¿Cuántas filas tiene una tabla de verdad para cuatro variables? 16. O sea, nos faltan 6. Entonces, lo que vamos a hacer ahora es construir las tablas de verdad a partir... de esta tabla de transición, o sea, esta tabla de las transiciones que quiero que ocurran. Yo quiero que pase de acá a acá, o sea, en realidad, quiero que pase de acá a acá en el futuro, instante n más 1, que significa que necesito poner en este instante estas entradas para que eso ocurra.

Sí, podría hacerlo. No, van a ser X. O sea, se puede hacer. Si tenés mucha práctica, tirate. Si no, no. Porque errarle es muy fácil. No lo voy a hacer. Voy a hacer el viejo y querido método de pasarlo primero a la tabla, porque yo lo suelo errar. Así que voy a ser meticuloso y metódico antes que saltarme algún pasito. Entonces vamos a hacer Q3, Q2, Q1, Q0, tabla de verdad con D3, D2, D1, D0.

Fíjense que ahora no me importa el N, está todo en el mismo N, entonces ni siquiera lo pongo. Y acá voy a poner las combinaciones tal cual en el orden que van siempre.

## 00:51:03 – 00:56:08

Bien, ahí tengo las... Y ordenemos la tabla. Los dos primeros son iguales, ¿no? En el mismo orden. 0, 0, 0, 1. 0, 0, 1, 1. El tercer cambio, si quieren vamos más fácil es mirar allá y poner acá. 0011, 0011 es este de acá. Y va a dónde? Va a 0010.

El siguiente es 0010, o sea que es el de arriba. 0010 va a 0010. 1, 0. Ok, entonces ya puse este, este, este, este. Ahora viene el 0, 1, 1, 0. 0, 1, 1, 0 va al 0, 1, 1, 1. Luego viene el 0, 1, 1, 1 va al 0, 1, 0, 1. Después viene el 0101. 0101 que va al 0100.

Y después viene el 0100 que va al 1100. Bien, en donde estaba, estaba en este, ¿no? O sea, hice este, este, este y este. me falta hacer el 1100 1100 que va al 1101 y me falta el 1101 que va al 0000 ok entonces simplemente lo que hice fue reescribir esa tabla ordenando las cosas en función de el orden binario de las filas típicas de una tabla de verdad de cuatro variables. Y me quedaron uno, dos, tres, cuatro, cinco, seis filas que no tienen una correspondiente salida de.

¿Por qué? Porque corresponden a los seis códigos gray que no vamos a usar. Como no vamos a usarlos, ¿Qué sucede? ¿Me importa cuánto valen los D en este caso? ¿O en este, o en este, o en este, en cualquiera de los casos que lo voy a usar? No, porque no voy a pasar por esa cuenta. El contador no va a pasar por ahí, con lo cual, como no va a pasar por ahí, no me importa cuánto valga. Cuando tengo esas situaciones, acuerdan que nosotros usábamos una técnica para lograr mayor minimización. ¿Cuál técnica usamos?

Le ponemos X y después asignamos las X a 0 o 1 en función de nuestra conveniencia. Cuando hacemos el mapa de Carnot. ¿Se entendió hasta aquí? ¿Se entendieron los pasos? O sea, primero dijimos cómo íbamos a contar. Código Gray. Después, armamos una tabla que me decía, dado un cierto valor actual de las salidas Q, ¿cuál era el nuevo valor de las salidas Q que yo quería? Q en N, Q en N más 1. Tanto para Q3, Q2, Q1, Q0. Luego nos acordamos que para lograr eso podíamos usar la ecuación del FIFLOB tipo D, ese que estamos usando, que me dice que

## 00:56:08 – 01:01:08

QN más 1 es igual a D en N. O sea, lo que aparece en la salida en instante siguiente es lo que está ahora en la entrada D. Y a partir de ahí convertimos esa tabla de lo que yo quería que pasara con mi contador en una tabla que me vincula variables en el mismo instante de tiempo. Las entradas D de Office Flops con las salidas Q de Office Flops. Y a partir de ahí construimos la tabla de verdad agregando, primero ordenando las filas porque estaban desordenadas y agregando X para las filas que corresponden a los códigos grey que no vamos a usar en la cuenta porque decidimos contar hasta 10.

¿Ok? ¿Y ahora qué hacemos? Ahora encontramos las expresiones mínimas algebraicas que implementen las funciones D en función de las Q. Hagamos un par de ejemplos. Por ejemplo, vamos a hacer el... el D0. Bien, el de 0 tiene 1. Vamos a ponerlo por acá. 00, 01, 11, 10. 00, 01, 11, 10. El de 0 tiene 1 en 0000.

Acá. En 0001. 0001. En 0110. 0110. En 0111. En 011. 1, 1. Y tiene 1 finalmente en el 1, 1, 0, 0. 1, 1, 0, 0. Y luego tiene x en 1, 0, 0, 0.

1, 0, 0, 0. 1, 0, 0, 1. 1, 0, 1, 0. La bajo y 1, 0, 1, 1 también lo tiene, así que ya quedó. Y también tiene X en 1, 1, 1, 0. 1, 1, 1, 0. Y 1, 1, 1, 1. Bueno, ¿cómo organizamos esto? ¿Hay rectángulos de 8? De 16 claramente no hay, ¿no? ¿Hay de 8?

No, no hay. ¿Hay de 4? No. Sí. ¿Cuáles? Los laterales de arriba. Efectivamente, esto y esto es un cuadrado de 4. El de abajo del medio. ¿Ya está?

Me falta este 1, ¿no? Para empezar. ¿Y si hago esto? Es de 4. ¿El que has hecho vos? Sí. Sí. Sí. Es una expresión equivalente, no mínima. Es correcta, sí. La palabra correcta te va a dar, desde el punto de vista de la función, te da lo mismo.

No va a ser la expresión mínima en dos niveles que obtenés por Carnot. ¿Ok? ¿Ok? Bien, entonces D0 es, este de acá es Q2 y Q1. Este de acá es Q2 techo y es Q1 techo. Y finalmente este de acá es Q3. Y 1.

Sí. Claro, por eso es que en realidad no es mínimo. Lo que dice el compañero, acá adelante, acotó que lo que sucede cuando no se minimiza con el rectángulo más grande disponible, como podría haber sido

## 01:01:09 – 01:06:08

el uno que nos estaba quedando solito ahí, lo hubiéramos hecho con uno de dos y no con uno de cuatro, que optamos finalmente, lo que sucedía era que iba a aparecer un término con más variables. Ese término iba a tener tres variables, por lo cual íbamos a precisar una AND de tres en vez de tener una AND de dos, como tenemos ahora. Entonces, desde el punto de vista lógico, El resultado es el mismo porque los unos siguen estando en el mismo lugar. En realidad, el resultado lógico para lo que te interesa, que es el contador, es el mismo. La función no es igual. ¿Por qué? A ver si alguien se da cuenta por qué la función no es la misma en realidad.

Exacto. Porque vos al agrupar las X, estás asumiendo que las X valen 1. Si vos no las agrupás, estás asumiendo que valen 0. Con lo cual, la función en realidad te va a dar distinta en los puntos que no te interesa. Como para el contador no importan, a los efectos del contador son equivalentes. Pero no son la misma. Bien, hagamos otra. Hagamos... Hagamos por ejemplo D3. Puedo hacer alguno otro. Bien.

D3 vale 1 en 0100. 0100. Y vale 1 en 1100. 1100. Y después tenemos las X que son básicamente las mismas X que en todos. ¿Ok? Repitamos. 0100. Perfecto. ¿Tenemos rectángulos de 8? No. ¿Tenemos rectángulos de 4?

Sí. Tenemos este. Bien. ¿Tenemos alguno más? Sí. D4 no tenemos más. Como todavía nos falta un 1 para cubrir, tenemos que bajar y usar un rectángulo de 2. ¿Cuál usamos? El obvio. Este de acá. Entonces D3 me queda este término que ya sabemos que es Q3Q1 más este de acá que va a ser D3 que va a ser Q2 que está directo y Q1 Complemento y Q0 complemento.

Pero no es mínimo. Ah, tenés razón. Tenés razón. Es un caso en el que no te conviene hacer esto. Una muy buena observación. Sí. Sí. Porque en realidad... No estamos empleando el concepto de mínima cantidad. Entonces en realidad me está sobrando esto. Muy buena situación del compañero. En este caso aplica eso de que...

Aplica el concepto de mínima cantidad. Porque yo siempre busco que sea mínimo todo. Y más cuando hay X es donde empieza a... Empieza a aparecer ese concepto de que si fueran uno sería otro cantar, pero como son X, en este caso me conviene que esta X sea cero, al igual que las otras X, porque no me sirve para nada. Y entonces queda de tres solamente esto. Bien. Entonces hice D0 y hice D3. D3 que me quedó sencillo, lo voy a dibujar.

Es un AND. D3 que tiene a Q2.

## 01:06:15 – 01:11:17

Tiene a Q1 negado. Y tiene a Q0 negado. Y después hice T0, que es un poquito más complicado. Voy a tener que hacer una OR. Y voy a tener... Vamos a hacerla acá abajo para ser más sencillo. Tengo una, dos, tres AND, ¿no? Y ahí tengo Q2, Q1. Tengo Q1.

y tengo Q2 acá. Después tengo Q2 barra, Q1 barra es las barras de Q1 y Q2 por aquí. Y después la otra sale por aquí. Y finalmente tengo Q3, Q1. Q3, Q1. Q3 que está allá.

Y Q1 ya lo tenía por algún lado, ¿no? Si no me equivoco, ya lo tenía acá. Las otras dos entradas D que no hice se hacen igual, ¿no? circuitos con puertas AND y OR eventualmente. Aquí no usé el NOT porque usé los Q negados que son salidas que ya tiene FIFLOPS. ¿Se acuerdan que yo dije? Bueno, los fabricantes de FIFLOPS son buenos y te dejan las dos, te dejan la salida y salida negada.

¿Para qué? Para facilitarte la construcción de contadores o de cualquier circuito que podamos saber que también se usa. O sea, Después vamos a ver que los circuitos en general, los circuitos secuenciales genéricos, también son expresiones booleanas donde van a tener las salidas directas y negadas, con lo cual viene bien que el flip-flop ya las tenga. ¿Se entendió el procedimiento? ¿Sí? ¿Preguntas? Bien, sin más preguntas, ahora vamos a hacer un pequeño paréntesis en esto de estar diseñando, construyendo circuitos secuenciales, para ver otro circuito secuencial particular, especial.

Y ya la clase que viene vamos a retomar el tema de cómo diseñamos circuitos secuenciales en forma genérica. Pero lo que vamos a ver a continuación es un circuito secuencial que de alguna manera está vinculado a los flip-flops tipo D. Y que son las... Sí, decime. Todos los clocks van al mismo clock, ¿no? Todos los clocks van al mismo clock, sí. Exacto. Tenés razón, no lo dibujé, pero conviene... Porque

## 01:11:17 – 01:16:20

vos tenés que sincronizar todo con el reloj, que además tiene que ser el reloj del primero. Pero dado que van a cambiar todos al mismo tiempo, Y aquí la diferencia que van a cambiar en función de la ecuación que se le presenta en la entrada D, que es una ecuación en función de las cubas anteriores, las cubas actuales en realidad, que pasan a ser anteriores cuando se aplica la ecuación del flip-flop y llegamos al siguiente valor de cuenta. ¿Alguna otra pregunta de los contadores? Entonces, decimos, vamos a ver ahora en lo que queda de esta clase un circuito secuencial también especial, particular, que son las memorias RAM.

RAM significa Random Access Memory. Traducido literalmente es memoria de acceso aleatorio. Yo ya les conté que esto de la industria de la electrónica tenía una especie de obsesión con ponerle tres letras a todas las cosas que inventaba. Posiblemente esta sea de las peores tres letras que hayan elegido en la vida los de marketing de las empresas de electrónica en su momento. ¿A ustedes les gustaría trabajar con una memoria cuya gestión fue aleatoria? Sería complicado, ¿no?

O sea, si yo pido acceder a un elemento de la memoria, ¿no? Piense en la memoria como un array de elementos, ¿no? Quiero acceder al elemento y la memoria aleatoriamente, randomicamente, me devuelve lo que quiere. Está bravo, ¿no? O sea, también es complicado. Pero bien, vamos a tratar de explicar porque a alguien se le ocurrió. No estoy afirmando aquí que todos mis colegas del pasado eran todos chiflados y tenían un uso intensivo de sustancias psicotrópicas, porque no, no necesariamente es así.

Aunque algunos hubo que sí, pero no eran todos. ¿Por qué pasó esto? Bueno, es una historia bastante interesante. Pasó cuando se inventaron las memorias construidas con válvulas electrónicas y después con transistores y con circuitos integrados. ¿Qué pasó? Había que diferenciarlas de una forma de las memorias que se usaban hasta ese momento. Y las memorias que se usaban hasta ese momento en las computadoras, por ejemplo, en la...

en la ENIAC o alguna de esas de las generaciones, de las primeras generaciones de computadoras, estaban construidas con mecanismos muy ingeniosos para la época. Por ejemplo, estaban construidas mediante efectos acústicos. De las primeras memorias que se construyeron consistían en un resorte largo, largo, largo, que estaba, digamos, enrollado adentro de un gabinete, y se le colocaba una especie de parlante en un extremo del resorte y un micrófono en la otra punta. Ustedes han visto resortes, ¿no? Una vez un resorte cómo funciona. Bueno, si uno mueve el resorte en un extremo, le hace una oscilación, esa oscilación se propaga, por el resorte y llega al otro extremo.

Y la velocidad de propagación en el resorte es mucho más lenta que la velocidad de propagación en el aire. Algunas memorias más avanzadas, en vez de usar un resorte, usaban una cuba de mercurio. Ustedes saben que el mercurio es el único metal que es líquido a la temperatura ambiente. y tiene una densidad muchísimo más grande que el agua o que el aire, por supuesto. Entonces, como la velocidad de propagación del sonido depende de la densidad del

## 01:16:20 – 01:21:21

material, el sonido en el mercurio se propaga mucho más lento. Y el principio era el mismo. Se colocaba un parlante en una punta y un micrófono en la otra y entonces se mandaba vibraciones y sonidos y se codificaban los bits en esos sonidos. Entonces el sonido empezaba, salía del parlante y empezaba a recorrer el resorte, se ponía otro sonido, otro sonido, otro sonido, otro sonido, o sea, un bit, otro bit, otro bit, otro bit, y todos iban en fila recorriendo la cuba de mercurio o el resorte hasta llegar al micrófono, el micrófono los captaba, Los amplificaba y los alimentaba de vuelta en el parlante para que quedaran dando vueltas.

Entonces, para escribir un bit, yo tenía que esperar, o para leer un bit, yo tenía que esperar que el bit pasara por el micrófono para poder ser convertido a señal eléctrica. Y ahí saber si era un 1 o un 0. Lo mismo para escribir. Si yo quería cambiarlo, tenía que en ese momento escribir el nuevo valor del bit. Entonces, el acceso a los bits de esas memorias era secuencial. O sea, yo no podía acceder directamente al bit o el conjunto de bits que yo quería. Tenía que ponerme a esperar que pasara la marca del primer bit estaba marcada de una forma, digamos, eléctrica. Y a partir de ahí contar 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 52, 53, 54, 55, 56, 57, 58, 59, 51, 52, 53, 58, 59, 51, 52, 53, 59, 52, 53, 59, 52, 53, 59, 52, 53, 59, 52, 53, 59, 52, 53, 59, 52, 53, 59, 52, 53, 59, 52, 53, 59, 52, 53, 59, 52, 53, 59, 52, 53, 59, 52, 53, 59, 52, 53, 59, 52, Pero bueno, como estaban las ROM y la RI, bueno, random sí, yo qué sé, no sé.

Pero viene de ahí el asunto, ¿no? Era hacer notar que el acceso no era secuencial, no estaba condicionado por los bits que estaban antes. Que yo podía acceder a cualquier conjunto de bits en cualquier momento del tiempo. Y de ahí vienen... La sigla, la famosa sigla RAM. Y bueno, ¿y qué son las RAM? Bueno, las primeras RAM, salvando, digamos, esas que se construían con cubas de mercurio, muy amigable con el medioambiente, ¿no? O sea, si te rompieron la memoria de esas, así es un desastre ambiental que no te imaginás.

Bueno, salvando esas, las memorias electrónicas, las que se construyeron a partir de las válvulas electrónicas, ¿se acuerdan que cuando les mostré la presentación de la historia, en un momento les mostré una foto de dos personas sosteniendo un coso así? Eso era una memoria de 24 bits, construida con válvulas electrónicas. Era algo que medía como, no sé, un metro. Y eso eran 24 bits. Las primeras, ¿no? Claramente cambió mucho, ¿no? Porque ahora te meten millones, miles de millones de bits en un pedacito de nada, pero bueno.

La base de eso, de esas tecnologías electrónicas, ¿qué es? Algo que ustedes ya conocen y que lo vimos la clase pasada. ¿Qué dijimos que era la base del almacenamiento de bits? Los freeflops tipo D. Y entonces, las memorias comunes, las primeras que existieron, están construidas en base a freeflops tipo D. O sea, el freeflop tipo D, Son la base de esas memorias. Y consisten básicamente en arreglos de flip-flops tipo D.

## 01:21:21 – 01:26:22

Esas memorias RAM construidas en base a arreglos de flip-flops tipo T se denominan static RAM. Vamos. Otro nombre fantástico. La traducción static es evidente, es estática. ¿A ustedes la palabra estática les da sentido de qué? Quieto, estable, no cambia, nada, está siempre igual. ¿No? ¿No? ¿Qué es lo que yo espero de una RAM? Que cambie, que guarde lo que yo le pido, yo qué sé, ¿no? O sea, otro nombre de esos fantásticos, pero que después también le vamos a encontrar una explicación de por qué.

Las primeras memorias no se llamaban Static RAM. Se pasaron a llamar Static RAM a partir de otras que aparecieron mucho más cerca en la historia. Pero primero concentrémonos en estas memorias iniciales, en las memorias electrónicas iniciales que dijimos construidas en arreglos de free-flops tipo... De estas hay dos clases, dos tipos de organizar esos arreglos de flip-flops. Están lo que se llaman registros. También lo pueden encontrar por ahí con la palabra latch.

Aunque la palabra latch se usa para mucha cosa. Pero también lo ustedes pueden encontrar a veces en la literatura o en internet. La palabra latch para definir a este tipo de memoria. Que básicamente es una organización de una palabra de n bits. Esta que escribe. Una palabra de n bits. Que se representa por una caja negra donde tiene Qn-1 a Q0. Y tiene Dn-1 a D0.

Y tiene un clock. Y tiene un output enable. Y también a veces tiene un chip select. O un G, un gate, una entrada de control. O clock enable también. Hay distintos tipos. La particularidad de estas memorias registros, los registros, es que las entradas están separadas de las salidas. Son NF y FLOCK tipo D que comparten el clock. El output enable hace lo mismo que hacen las ROMs.

O sea, deja la salida flotante o no. Y el gselect o clock enable lo que hacen es activar la posibilidad de escribirlas. O sea, habilita que yo, cuando viene el flanco de arreglo, escribo en el registro. Pero esencial de este tipo de memorias es que son de una palabra sola. Y después están las RAM, las comunes, digamos. La Static RAM, como quieran, porque esta también es estática en definitiva. Que básicamente... Tenemos... M entradas de dirección de address y N salidas de datos que en realidad no se llaman Q, perdón, me equivoqué acá.

## 01:26:22 – 01:30:53

Vamos a ponerlo ya directamente D. Tienen el output enable. Pueden tener un chip select. Y tienen una que se llama R barra W complemento. Sí, perdón. Bueno. Sí, tienen clock. El clock a veces está hecho con el rewrite, pero tiene clock. Vamos a poner que tiene clock. Porque es el más genérico, como bien decís.

Entonces, ahora tengo 2 a la m por n freeflops tipo D. Porque tengo m bits que funcionan como bits de dirección. Los bits de dirección seleccionan simultáneamente n freeflops tipo D cada vez. Es como la ROM. ¿Se acuerdan la ROM cuando teníamos los bits de entrada? Me seleccionaban los bits que iba a presentar a la salida. Bueno, acá en vez de seleccionar con puertas AND que tenían fijado el valor 01 de acuerdo al valor que quería yo que apareciera en la salida de la ROM.

Acá voy a estar seleccionando field drops tipo D. Y las D, a diferencia de las ROMs donde son solamente salidas, en las memorias RAM, en las static RAM y en general en cualquier memoria RAM, son entradas-salidas. O sea, lo que diferencia a esta organización del registro es que en el registro están separadas las salidas de las entradas y acá están juntas. La misma patita del circuito integrado sirve para entrada y para salida. ¿Quién determina si es entrada o salida? Lo determina la señal de read write. Esta entrada R barra W negado significa que si está en 1, estoy leyendo, Y por lo tanto en ese caso las D son salidas y si está en cero estoy escribiendo y en ese caso las D son entradas.

Bien, ¿cómo podemos construir? ¿Cómo se descubría a ustedes construir? Vamos a hacerlo con flip-flops tipo D, por ejemplo. Una memoria de estas. ¿Cómo harían ustedes si les pidieran diseñar una memoria RAM? Y les dijeran, bueno, tenés compuertas en general o bloques constructivos que ustedes deseen y flip-flops tipo D. Vamos a suponer con clock enable para para simplificar. O si quieren sin clock enable ya practicamos como era el clock enable. O sea, flip-flops tipo D clásicos. Yo voy a tener un conjunto de flip-flops tipo D.

## 01:31:24 – 01:36:25

¿Qué se les ocurre a ustedes hacer? Cuchillo de apuestas. Primero, ¿cómo organizarían los fifrótipos D? Yo ahí ya dibujé una columna, pero ¿cómo pensarían ustedes? Para cada combinación de... de la entrada. Perfecto. El compañero propone que tenemos que pensar algo que para cada combinación de las A de entradas me seleccione un conjunto de flip-flops y los presente a la salida-entrada porque ahora no tengo claro si los D son salida-entrada. Todavía tengo que... Pero por lo menos selecciono los flip-flops.

¿No? Perfecto. Eso es muy parecido a lo que hacíamos con la ROM cuando elegíamos el conjunto de ANDs que íbamos a Usar para determinar la salida. ¿Se acuerdan? ¿Y cómo elegíamos el conjunto de ANDS en aquella oportunidad? ¿Qué usábamos? No. Para seleccionar, para elegir a partir de una dirección, un decodificador. Usábamos un decodificador.

Y entonces... Las entradas A las ponemos en el decodificador y el decodificador me va a elegir 2 a la m menos 1 una cierta y la 0. O sea, me va a generar de 0 a 2 a la m-1 líneas que se van a activar una y solamente una, por vez, en función de la combinación de las entradas A. ¿Ok? Acá elijamos, por ejemplo, la J y la J me va a permitir elegir Vamos a hacer lugar.

La J me va a dejar elegir la columna J de cuántos Free Flops tendría que colocar acá. No. N. Acá iba a tener N Free Flops por columna. Y la columna J va a quedar elegida y va a elegirme N piflops que corresponden a esa columna. Bien. Ahora vamos a concentrarnos ¿Qué tengo que hacer en este feedflop?

Uno solo. Vamos a ver el circuito de un solo feedflop. El que ocupa la fila I. El I. Entonces, ¿qué tengo que hacer ahí? Primero, el clock de este, así como el clock de todas, de todos los flip flops, de todos, todos, todos va a estar conectado a quién? Al clock, a la entrada del clock de la memoria. No? Entonces.

## 01:36:26 – 01:41:28

De alguna forma. Yo podría haber usado. la lógica de selección del decodificador para bloquear el clock de todos menos del que quería. O sea, habilitar solamente el clock del que quería con un AND. Se acuerda que eso tenía un problemita de riesgo por el cual construíamos el clock enable. Entonces vamos a hacerlo con clock enable. Y para hacer el clock enable, ¿qué tengo que hacer? Tengo que de alguna forma tomar el valor actual de Q y elegir entre el valor actual de Q o el nuevo valor que quiero grabar cuando está seleccionado ese piflobe en particular.

¿Se acuerdan de eso, no? que se hacía con una OR aquí y teníamos una AND, dos ANDS y una AND entraba el propio Q y aquí que iba Aquí entraba el valor que quería grabar y esto tenía negado aquí y directo aquí lo que? El CE, el Clock Enable. No? Ok, vamos a llamarle CEIJ.

Porque vamos a dibujarlo más acá, por ahí ya me quedó medio chiquito. Ok? Si quieren vamos a ir dibujando acá más grande el caso del FIFLOCK S. Tengo el D, el Q, el CLOCK. El CLOCK está unido, como dijimos, al CLOCK GENERAL. Y para el D vamos a implementar el CLOCK ENABLE Bien, este clock enable que está acá, ¿no?

¿En qué condición tengo que elegir uno u otro? ¿De qué va a depender? Va a depender de J, sin duda, de esta. O sea, en principio dependería de J. Cuando elijo J, tengo para, o sea, cuando J está en 1, habilito que entre lo que tengo que grabar. Cuando J está en 0, lo que hago es copiar lo que ya estaba. Ahora, ¿de qué más depende? De Rw, exacto. Porque en realidad yo quiero grabar solamente cuando Rw es cero. Si Rw no es cero, yo no quiero grabar.

Entonces, en definitiva, quiero memorizar lo que ya está. Entonces esto va a resultar de un AND entre J y ¿quién? R.

## 01:41:30 – 01:46:33

¿RW? ¿RW? O sea, te voy a decir que acá va directamente RW. Vamos a ver. ¿Por qué? Bien. Yo quiero que esto se active realmente para escribir, para que tome este cuando esto esté para escribir y esté seleccionado. Esto está para escribir cuando está en cero. ¿Por qué? Con lo cual, tengo que negar esta entrada y ponerle el rw. Cuando rw está negado y j está seleccionado, o sea, cuando estoy en write, porque está en 0, y cuando j está en 1, esto va a dar 1, me va a bloquear esto y me va a dejar escribir.

En cualquier otro caso, ya sea porque estoy en read o porque no está seleccionado, estoy copiando. Sí. Sí. Bueno, ahora vamos, ahora vamos. Calma. Sí. Grabo de una columna entera porque grabo una palabra. Yo estoy analizando solamente un bit, pero en realidad porque estoy analizando este bit. Esto que está acá es eso que está ahí, amplificado.

Lo mismo se repite para todos estos. Solamente que el que está más abajo es el 0 y que está más arriba es el n-1, ¿no? O sea, este es el n-1. Este es el 0. El d. Este es el d. Sería el dn-1j y el d0j. ¿No? No podés. Claro, porque vos estás escribiendo. Fíjate que el diagrama es así. Cada vez que yo elijo una dirección y leo o escribo, hago todos los n bits al mismo tiempo.

No puedo seleccionar un bit solo para cambiar. Por lo menos en esta organización, ¿no? O sea, tendría que tener una memoria de un solo bit de salida o entrada. Bien. Bueno, sigamos un poco. El compañero dice, bueno, ¿y ahora cómo hacemos para leer esto? Porque, a ver, esto de acá sería la entrada que quiero escribir. La entrada que quiero escribir debe estar por acá, ¿no? Que es el D, este es el I, ¿no?

El D es su I. Entonces yo conecto esto a la patita de salida. Y cuando está como entrada, escribo. De hecho, estoy seleccionando nada más que cuando estoy efectivamente escribiendo, con lo cual esto va a ser una entrada. Un cuadrito así. Pero me falta ver un poco, como dice el compañero, ¿cómo hago para leer esto? ¿Cómo hago para que aquí aparezca quién? ¿Quién tiene que aparecer en D sub i cuando leo? Q. Este. Nos falta esa parte.

¿Vos tenías una pregunta? Sí. El crop enable. ¿Es este? ¿Este es este? Es por columna. ¿No? Claro. J. O sea, este de acá aplica el mismo. A ver. Dado que no depende de otra cosa, depende solamente de la columna y del rewrite. Va a ser el mismo, esta misma señal va a ser para todo el flip flop de la columna.

Esa selección. Bueno, nos falta. ¿Qué hacemos con esto? ¿Puedo meter un cable acá? ¿Por qué no puedo meter un cable ahí? Está tentador, ¿no? El ciclo de la raya y nos vamos todos a dormir. Habría problemas cuando metes datos. ¿Qué problemas? Claro. Porque, ¿qué pasa?

Lo que dice el compañero es, si yo pusiera un cable acá, estaría conectando una salida con potencialmente una salida que está intentando escribir algo en memoria.

## 01:46:34 – 01:51:35

Tengo dos salidas enfrentadas. ¿Se acuerdan qué? Si estaba en el mismo estado 0, 1, bárbaro, no pasa nada. Pero si estaba en estados contrarios, cortocircuito, destrucción de todo. O sea, no. No funciona. Ahora, ¿cómo arreglamos eso en su momento? ¿Qué hicimos al parecer? Tree state. Exactamente. Lo que dice por ahí, no sé quién fue el que dijo.

Lo que dice el compañero es, para eso tenemos, se creó, se inventó el tristate. Para lograr resolver este intríngulo es de que dos salidas nos enfrenten intentando las dos colocar un valor en un cierto punto del circuito. Entonces lo que tendríamos que poner por acá es un tristate. Y ese tree state, ¿quién debería controlarlo? Debería controlarlo, dice el compañero, el rewrite. Sí, el rewrite. Perfecto. ¿Alcanza? O sea, el rewrite estoy de acuerdo porque... El tree state, cuando el read es cero, ¿qué tiene que hacer?

Apagar la salida, porque cuando es cero estoy escribiendo. Con lo cual, lo que yo tengo que esperar es que alguien me quiera poner el valor en la memoria. Con lo cual, tengo que desactivar la salida de ese buffer tree state. O sea, que el read write claramente va como parte de la lógica de control del output enable. ¿Qué más va? Como parte de la lógica de control de output enable. Es J. Porque si no está seleccionado ese flip-flop, yo no quiero que salga. De hecho, ¿se acuerdan? Que en realidad, si esto fuera lógica pura, yo tendría que pasar todas las columnas, todo el off y flop de la fila Y de todas las columnas por una inmensa OR para generar la salida.

Y ahí tendría que pasar por un AND primero para seleccionar en función del J y todo lo demás. Pero también puedo hacer un OR cableado. Dado que estoy usando el three state, puedo usar un OR cableado. Entonces lo que hago es Deshabilito la conexión entre Q y DI si no estoy en lectura y si no estoy seleccionado. ¿Y qué más? Hay otra señal más que tengo que considerar. ¿Más que el Chisfelect?

El Opu Nebre, que justamente el Opu Nebre, ¿qué era? Era... el que sacaba a treeStake, el que ponía en treeStake las salidas del circuito. Con lo cual esto es una lógica donde influye el rewrite directo en este caso, influye el Jota, el selector e influye el outputEnable. Los tres tienen que estar en uno para que yo habilite a que Q aparezca en DI. Porque voy a estar leyendo, voy a estar leyendo ese FIFLOB o esa columna, en realidad la J, y voy a estar con salidas de la RAM habilitadas. Porque el output de la RAM está en I.

¿Se entendió? ¿Sí? Bien. Y ahora vamos a ver ¿Por qué estas memorias se llaman Static RAM?

## 01:51:36 – 01:56:35

Se llaman Static RAM porque hay otras que se llaman... ...Dynamic RAM. En realidad las pobres Static RAM... ...eran RAM, nada más no tenían... ...un nombre propio. Eran las RAM las que dominaban el mercado. Hasta que... ...un japonés... Tuvo una brillante idea, revolucionó el mercado con unas memorias mucho más baratas que las conocidas como RAM hasta ese momento y las bautizó como memorias dinámicas. Porque tienen swim, se mueven, hacen ejercicio, son gente de memorias muy dinámicas, pasan cambiando.

Otro nombre medio extraño que arranca de esto. Obviamente, el japonés que las inventó venía del palo de la electrónica. No venía del palo de los FIFLOPS, de la lógica, de la eje de Boole y todas esas cosas. Venía de la electrónica Puy de Boole. ¿Y cuál es el problema? El problema es que las memorias construidas en base a flip-flops como la base del bit. La mínima expresión en cantidad de transistores para obtener un bit es 6.

O sea, el circuito electrónico más simple que yo puedo hacer para construir las dos NORs, cruzadas, todo eso que me da lugar al flip-flop tipo D. Son seis transistores. Como ustedes saben, en cada estadio tecnológico de fabricación de circuitos integrados, yo tengo disponible una cierta cantidad de transistores en cada una de las pastillas, en cada uno de los chips. Con lo cual, si la tecnología disponible me dejaba, me permitía, no sé, construir un millón de transistores en un chip y va a poder construir groseramente un millón de IOS 6 bits de memoria en ese chip. En realidad, groseramente, porque falta poner todos los que es preciso para el decodificador y para todos los circuitos auxiliares.

Simplemente para pensar en términos. A este buen señor se le ocurrió pensar y dijo, pero hay un detalle. ¿Se acuerdan de los transistores? Se acuerdan que yo les dibujé este transistor que tenía un gate, un source, un drain o el otro, inclusive el bipolar que se llama el colector, el emisor, la base. ¿Se acuerdan que les expliqué que este transistor se construía en definitiva teniendo silicio que está contaminado de una forma y silicio contaminado de otra forma haciendo un sándwich? Bueno, la generación de ese sándwich en la frontera entre el silicio de un tipo y el silicio de otro, genera lo que se llama una capacidad parásita, un condensador parásito.

que va aquí o aquí. ¿Qué es un condensador? Un condensador es uno de los elementos básicos de la electricidad o de los circuitos eléctricos. Es aquel que es capaz de acumular carga eléctrica. Entonces, esa capacidad parásita, ¿por qué parásita? Porque no es deseada. En particular no es deseada porque me molesta a los efectos de lo que yo quiero que hagan los transistores estos. Yo los transistores los quiero que rápidamente pasen de conducir a estarse apagados, o sea, cortados, y de vuelta a conducir apenas yo cambie la señal de entrada.

Pero para poder hacer eso tengo un detalle. La carga que se me acumula aquí en esta capacidad parásita tengo que desalojarla para cambiarla de signo. Si tenía exceso de electrones, tengo que quitarlos y generar déficit de electrones para bloquear o para acelerar el flujo de electrones en el circuito principal. Entonces, esa incapacidad para la citalería siempre fue un problema para los fabricantes de integrados, porque molesta y

## 01:56:36 – 02:01:39

perjudica la frecuencia de trabajo del transistor y, por tanto, del integrado. De hecho, al chicar la geometría, hacer los transistores cada vez más chiquitos, disminuye esa capacidad de parásita y permite ir más rápido. Pero este señor dijo, ¿qué pasa si yo uso la carga eléctrica que se almacena allí? ¿Qué pasa si hago a propósito transistores medio pelo? que tengan una capacidad parasita alta. O sea, en vez de ir a favor de mejorar el transistor, lo empeoro. Y uso esa carga eléctrica para guardar información.

Por ejemplo, si hay carga es un 1, si no hay carga es un 0. No es tan simple, es un poquito más complejo, pero para fijar ideas simplemente asocio la existencia de carga a uno de los estados lógicos que quiero representar. Entonces, en realidad, ¿cuántos transistores es preciso por bit? Una. Paso de seis transistores para tener un bit, para guardar un bit, a tener un solo transistor para guardar un bit. O sea, que al mismo estadio tecnológico de fabricación de circuitos integrados, o sea, de densidad, de cantidad de transistores por milímetro cuadrado que puedo poner, tengo memorias seis veces más grandes.

Con lo cual, claramente, si ustedes van a la feria y en un puesto las frutillas están a 100 pesos y en otro puesto el kilo de frutillas está a 600, ¿cuál compran? La gente empezó a comprar las memorias dinámicas. Para poder hacer estas memorias, en realidad el hombre tuvo que darle muchas vueltas a la cosa porque tienen algunos otros detalles. Además de esa capacidad parásita que se genera, hay otro elemento físico que se genera también en la compuerta, en el sándwich de silicio que se arma, que es una resistencia parasita. O sea, los semiconductores son semiconductores, pero no perfectos, con lo cual algo conducen para los dos lados.

No es que solamente conducen en un sentido los semiconductores, también conducen muy poquito hacia el otro lado. Y eso se representa, desde el punto de vista eléctrico, como una resistencia que está allí, de un valor muy alto, porque son buenos semiconductores, o sea, son realmente buenos, pero no perfectos. Y entonces, ¿qué pasa? Esto seguramente ustedes no se acuerdan, pero en el liceo lo vieron. Se forma un circuito. Con una resistencia y un condensador. Y cuando yo le pongo una resistencia y un condensador, ¿qué pasa con el condensador y su carga?

Se vacía. Se descarga. Entonces, las memorias Dynamic RAM estaban muy buenas porque permitían una gran densidad y aprovechar muy bien la tecnología de fabricación de integrados, pero perdían el valor. Entonces, lo que hizo el diseñador del circuito dijo, no hay problema. Lo que hago es, periódicamente, las leo y las vuelvo a escribir. Y eso no era tan complicado. ¿Por qué? Porque en realidad, Para poder leer si hay carga o no hay carga, ya digo, estoy simplificando, pero más o menos es así.

Y saber si hay un bit en uno o un cero, tengo que desalojar la carga para que esa corriente me genere una transición a algún lado y la pueda detectar. Con lo cual, la lectura de un bit de información guardada en memoria de RAM, Dynamic RAM, es instructiva. Con lo cual, La propia memoria, cuando yo la leo, se vuelve a escribir. Entonces no fue tan complicado decir las escribo periódicamente, porque en definitiva significa las leo periódicamente.

## 02:01:40 – 02:06:40

Me alcanza con leerlas porque ellas auto, digamos, recargan cada vez que las leo. Ese circuito se llama, o esa propiedad, Eso que tengo que hacer es el refresh. Tengo que refrescar las memorias periódicamente, sino se pierde. Las primeras de RAM, las primeras Dynamic RAM que existieron, ese circuito de refresh estaba fuera. Y si uno no tenía cuidado, podía hacer desastres. Después ya las memorias empezaban a tener el circuito de refresh adentro y ya está todo muy fácil. Para ser fácil, hablando de simpleza, el tema del refresh inventaron una organización muy particular.

Las primeras memorias dinámicas tenían un único bit. Y tenían... M sobre dos entradas de dirección. Y tenían una entrada que se llamaba CAS, otra que se llamaba RAS, aparte del output enable y el chip select también. ¿Por qué puse am sobre 2? Porque en realidad esa memoria tiene capacidad de 2 a la m bits. Pero no presentan a la entrada las m bits de dirección para formar las 2 a la m palabras de un bit.

¿Por qué? Porque la organización es matricial. Imaginen una matriz de M sobre 2 por M sobre 2. Y estos elementos, cada uno de estos es el transistor que almacena el bit. Y entonces esto de acá Es el CAR que es Column Address Register. Acá hay un RAR que es el Row Address Register.

Este era el Column. Estos tienen como entradas... Acá vienen las A. Y acá vienen también las A. Acá viene la entrada CAS. Acá viene la entrada RAS. Entonces para seleccionar un bit yo tengo que presentar la dirección de la columna y activar el CAS que es Column Address Stroke. La S esta es de Stroke. Entonces con el Stroke yo lo que hago es cargo lo que presenté en los bits de entrada de la dirección Lo cargo en el registro de columna.

Y después hago lo mismo con el registro de fila, el route. Y recién cuando tengo esas dos cosas queda seleccionado el bit que puedo leer o escribir. En función del rewrite. ¿No puse el rewrite? Me equivoqué. Me olvidé del rewrite.

## 02:06:48 – 02:11:51

La ventaja que tiene esta organización es que refresca por columnas. O sea, cada vez que yo hago un cast, refresca toda la columna, por más que seleccione después para leer un solo bit, refresca todos. O sea, los vuelve a leer todos. Entonces, para refrescar la memoria, alcanza a acordar sucesivos CAS que voy refrescando, digamos, mucho más bits por vez.

O sea, preciso menos tiempo para completar un refresh completo de la memoria. No tengo que leer cada uno de los bits, sino que en realidad tengo que leer... M sobre 2 veces menos, porque lo tengo por columna. ¿Se entiende? O sea, se organizan así para que el refresco sea más sencillo y más rápido. Pero ¿qué problema tiene como consecuencia? El acceder a un bit de esta memoria es más complejo y más lento. Porque tengo que primero presentar la dirección de columna, después presentar la dirección de fila y recién ahí leo. Eso me lleva, digamos, un ciclo, un periodo de reloj para sincronizar el RAS, el CAS, perdón, un ciclo de reloj para sincronizar el RAR y recién ahí puedo leer, recién ahí voy a obtener el bit.

En cambio en las otras yo simplemente pongo la visión completa de una y obtengo el bit. O sea, son más lentas pero son mucho más densas. Bien. Esto hizo desde siempre una gran diferencia entre las memorias dinámicas, que se llaman dinámicas porque tienen refresh en definitiva, y las memorias estáticas. Las dinámicas son más lentas por todo el tema este de que tienen que por lo menos hacer dos ciclos para escribir el RAS y el CASI, porque además consumen ciclos en el refresh.

Pero son más baratas. Las estáticas, que en realidad se empezaron a llamar estáticas para diferenciarlas de las dinámicas, por eso el nombre estática quedó muy extraño, era porque al japonés se le ocurrió poner dinámica a esta, patentó el nombre y entonces las otras tenían que ser distintas y pusieron estática. Las estáticas son más caras pero mucho más rápidas. Bien, después de lo que sucedió con el tiempo, es que las DRAM, que son estas, son las DRAM, son las Dynamic RAM, pasaron a una evolución tecnológica que pasaron a ser SDRAM, que son DRAMs sincrónicas.

Y ahí el sincronismo tiene que ver con que aparece un clock adicional. En las evaluaciones iniciales el clock estaba asociado con el CAS y el RAS. O sea, cuando yo daba el RAS ya estaba asumiendo que quería leerla y la leía. Después se le agregó un clock para sincronizar con el resto del sistema y todo lo demás. y ahí nacieron las Synchronous Dynamic RAM, que luego evolucionaron a las DDRAM, también conocidas como DDR. Son DDR no, DDRAM no. Las síncronos evolucionaron a las DDR. Y DDR son DDR de RAM. Todas son Dynamic RAM.

En realidad, si quieren, son S de RAM. Son DDR que es Double Data Rate.

## 02:11:53 – 02:16:53

Velocidad de datos doble. Son memorias dinámicas sincrónicas. que son del doble velocidad, que lo que básicamente consiste en que se leen tanto en el flanco ascendente del reloj de sincronismo como en el flanco descendente. Como se leen en el flanco ascendente y en el flanco descendente, lo leo al doble velocidad que las originales que solamente se leían en el flanco ascendente del reloj. Y después esto siguió, ya a partir de ahí se llamaban solamente DDR y aparecieron las DDR2, las DDR3, 3, la 4 y ahora andamos por la 5 más o menos. Creo que la popular ahora, la que se consiga un precio más o menos razonable, es la DDR4.

Estas memorias se califican por la frecuencia de trabajo, o sea, con qué reloj de sistema pueden trabajar. Y tienen distintos formatos de... tarjetitas de memoria que son compatibles con determinados zócalos. Y típicamente las DDR3 no son compatibles con las DR4, ni con las DR5, ni con no sé cuánto y todo. O sea, hoy hay que hacer un curso de posgrado para saber que voy a poner una computadora, ¿no? Pero bueno, está. Pero eso es parte de la industria y funciona así. Y entonces uno se tiene que acostumbrar y al final se termina acostumbrando.

¿OK? Y para terminar, en las notas hay cantidades de... Está actualizada, tampoco están muy actualizadas las notas, así que... Para terminar, vamos a hacer mención a una memoria muy particular, por si algún día la escuchan nombrar. Una memoria RAM que se llamaba NVRAM. La N de RAM, la N es de non volátil RAM.

¿Por qué hay un temita interesante con esto? Las memorias RAM, ya sean las estáticas construidas con flip-flops o las dinámicas construidas con las capacidades parásitas de los transistores, tienen la propiedad de que cuando yo le saco de energía al circuito integrado, ¿qué sucede? Se borra. Listo. Se apaga el flip-flop. Se apagó el flip-flop. No hay más energía para mantener las NOR entrecruzadas. Listo.

Se apagó. No hay más energía para mantener refrescado la capacidad del condensador de parásito. Se borró. Las no volátil RAM son no volátiles. No se borran. Pueden trabajar sin energía. O sea, se parece casi a una ROM. Pero en realidad están construidas con memorias de muy bajo consumo, con memorias estáticas, ese RAM de muy bajo consumo y una pila. Directamente le ponen una pila que estaba la fuente prendida, se alimentaba de la fuente, se iba la fuente y a través de un circuito electrónico con diodos y demás alimentaba de la pila.

Y se usaban estas memorias, y con esta anécdota terminamos, Para guardar, en su momento, históricamente, las primeras computadoras PC tenían una configuración. Había que configurarle qué disco tenían, cuántas disqueteras, cuánta memoria. Y todos esos parámetros se almacenaban en lo llamado setup de la máquina y se guardaban en una NVRAM. Y entonces las computadoras tenían en una parte, a veces había que retirar la tapa del chasis y demás, había un banco de pilas común y las pilas esas triple A, seis pilas, cuatro pilas, no sé qué. Tenía uno de esos estuches de plástico de pilas y con pilas.

Todo bárbaro hasta que apareció la primera versión en español del sistema operativo de OS de Microsoft, que era el primer sistema operativo antes del Windows que tenían las PCs. Y las primeras versiones de español, generaron todo un problema en los servicios técnicos de computadoras en toda la región de habla hispana. Porque la gente empezó a llamar, tengo un problema con la computadora. Bueno, señor, ¿qué problema tiene? No, no, tienen que venir a cambiarle la pila. ¿Por qué?

## 02:16:53 – 02:17:27

¿Que pierda confiación? No, no, no, porque me dice. ¿Qué le dice? Sí, sí, yo que escucho un programa y me dice error de pila interna. ¿Alguien sabe por qué? Stack overflow. Traduje un stack por pila, pila interno, uno la veía, estaban ahí, entonces la gente decía, no, está rota la pila. Alguien que venga, que venga un técnico, me la cambia. El problema de las traducciones al español. Nos vemos el viernes.
