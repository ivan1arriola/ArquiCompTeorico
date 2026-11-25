---
id: "T05_2022_clase_11_maquinas_de_estado_y_diseno_secuencial"
curso: "Arquitectura de Computadoras"
categoria: "por_tema"
tema_codigo: "T05"
tema: "Máquinas de estado y diseño secuencial"
tipo: "teorico_2022"
anio: 2022
numero: 11
titulo: "Clase 11: Diseño de máquinas de estados y ejemplos"
duracion: "02:11:03"
fragmentos: 26
subtitulos: 1743
palabras: 12437
fuente_vtt: "OpenFING/Teorico_2022/vtt_originales/2022_clase_11_maquinas_de_estado_y_diseno_secuencial.vtt"
archivo_jsonl: "OpenFING/Teorico_2022/2022_clase_11_maquinas_de_estado_y_diseno_secuencial_fragmentos.jsonl"
fuente_drive: "https://drive.google.com/file/d/1OgvTRZj1wsFXfWtGw7wn3DWP75gsus1h/view"
---

# Clase 11: Diseño de máquinas de estados y ejemplos (2022)

- **Tema:** T05 — Máquinas de estado y diseño secuencial
- **Tipo:** Clase teórica (2022) | **Año:** 2022 | **Duración:** `02:11:03` | **Fragmentos:** 26 | **Palabras:** 12437
- **VTT original:** `OpenFING/Teorico_2022/vtt_originales/2022_clase_11_maquinas_de_estado_y_diseno_secuencial.vtt` | **JSONL RAG:** `OpenFING/Teorico_2022/2022_clase_11_maquinas_de_estado_y_diseno_secuencial_fragmentos.jsonl`

> **Nota para agentes de IA:** Transcripción automática depurada en párrafos sin invención ni corrección académica del texto hablado. Contrastar términos técnicos contra `02_Apuntes_Teoricos/` y citar `id` + marca temporal.

## Índice de bloques (5 min)

| Bloque | Rango | Palabras | Inicio texto |
|---:|---|---:|---|
| `p001` | `00:00:01 – 00:05:10` | 538 | Bueno, hoy vamos a seguir con el tema de circuitos secuenciales. De hecho, ... |
| `p002` | `00:05:10 – 00:10:12` | 472 | ¿Qué va a suceder en el estado inicial? Si viene un cero, ¿qué hago? Porque... |
| `p003` | `00:10:12 – 00:15:12` | 527 | La entrada en realidad como es indiferente, no tengo, la codifico 0 a 1 si ... |
| `p004` | `00:15:12 – 00:20:12` | 464 | entrada. Y entonces esto básicamente lo que me dice es que esto que está ac... |
| `p005` | `00:20:12 – 00:24:39` | 308 | única que no cambia es q0 y está negado bien ¿Hacemos las salidas ese 1 y e... |
| `p006` | `00:25:50 – 00:30:45` | 428 | Bueno, el siguiente ejemplo que vamos a hacer es otro contador. A diferenci... |
| `p007` | `00:30:56 – 00:35:54` | 406 | cuando viene un 1 Me cambio y ¿qué sucede? La salida. Ahí pasa a ser 2. Si ... |
| `p008` | `00:35:57 – 00:40:56` | 414 | Bien, si la entrada es 0, paso a E2. Si la entrada es 1, me quedo en E1. Y ... |
| `p009` | `00:40:59 – 00:46:00` | 469 | Son tres flip flops porque los estados son de tres bits. Tres flip flops y ... |
| `p010` | `00:46:01 – 00:51:01` | 576 | Y aquí en estado 2, en 0, va el mismo estado 2. Con salida 0, 1. Aquí en el... |
| `p011` | `00:51:03 – 00:56:02` | 436 | hay que pensarla más, ¿no? Y además, cada columna cubo N más 1 se convierte... |
| `p012` | `00:56:04 – 01:01:05` | 211 | E, techo. Vamos a ver como ejemplo S0 también. No vamos a hacer todos porqu... |
| `p013` | `01:01:05 – 01:06:06` | 545 | cuando se pasan a los carnos, simplemente para no cometer errores, además. ... |
| `p014` | `01:06:07 – 01:11:07` | 467 | con la salida de ese comparador, digamos, afectar la entrada T para pasar l... |
| `p015` | `01:11:09 – 01:16:13` | 646 | Entonces, ¿en qué consiste el modelo de este ascensor? Este controlador asc... |
| `p016` | `01:16:13 – 01:20:48` | 550 | ¿Los botones cuáles son? Y coinciden con los botones de estado. Planta baja... |
| `p017` | `01:21:25 – 01:26:29` | 429 | ¿Se entendió el diagrama de estados? ¿Sí? Próximo paso de la metodología. P... |
| `p018` | `01:26:31 – 01:31:31` | 437 | va a ser la entrada 1 en N, la entrada 0 en N va a ser Q1 en N más 1, Q0 en... |
| `p019` | `01:31:33 – 01:36:31` | 415 | y S. Y acá me va a quedar 0 0 0 0, 0 0 0 1, 0 0 1 0, 0 0 1 1, 0 1 0 0, 0 1 ... |
| `p020` | `01:36:36 – 01:41:37` | 409 | A ver si adivinan cuánto tiene que dar D0. E0, ¿por qué? Porque, claro, com... |
| `p021` | `01:41:38 – 01:46:38` | 616 | A modelar máquinas que pretendemos construir con circuitos electrónicos. O ... |
| `p022` | `01:46:41 – 01:51:41` | 517 | Otra cosa que es muy habitual representar como máquina de estados son los p... |
| `p023` | `01:51:42 – 01:56:41` | 660 | El servidor me tiene que contestar aceptando el pedido de iniciación de la ... |
| `p024` | `01:56:42 – 02:01:40` | 488 | Porque en definitiva el objetivo es lograr tener el circuito final. ¿Ok? En... |
| `p025` | `02:01:49 – 02:06:52` | 505 | Hacer lo que tenga que hacer. ¿Y qué es hacer lo que tenga que hacer? O sea... |
| `p026` | `02:06:54 – 02:11:03` | 504 | O sea, yo la invoqué, invoqué la ejecución de la función, de la rutina, dig... |

---
## 00:00:01 – 00:05:10

Bueno, hoy vamos a seguir con el tema de circuitos secuenciales. De hecho, hoy es la última de las clases que vamos a tocar en particular este tema. Y lo que vamos a ver hoy son algunos ejemplos de cómo aplicar la metodología del curso, la llamada metodología del curso, la metodología de diseño que detallamos la vez pasada, a distintos ejemplos que vamos a ver, vamos a ver dos o tres ejemplos el día de hoy, de manera tal de practicar un poco cómo es esa metodología, cómo se aplica esa metodología. Primero vamos a aplicarla en algunos casos, digamos, más clásicos o más vinculados a lo que es lo que uno espera aplicar en un circuito de este tipo.

Y después también vamos a aplicarlo a un ejemplo que se escapa un poco de la informática o de la parte más abstracta de reconocer secuencias y demás. Entonces. Primero, pregunta. ¿Se entendió cómo es la metodología? ¿Se entendió cómo son los pasos? ¿Se entiende lo que es el concepto de máquina de estados, los estados? ¿Más o menos eso está claro? ¿Alguna consulta al respecto? ¿No?

Bien. Entonces, la idea es aplicar la metodología a construir un circuito que el primero que vamos a ver es un contador binario Módulo 4. ¿Qué quiere decir? Que cuenta 0, 1, 2, 3. Nosotros ya vimos cómo construir contadores. ¿Se acuerdan que una forma de construir contadores binarios, en particular, la forma más sencilla que hay es cómo. Usando qué.

Freeflops tipo T. Aprovechando qué propiedad de los flip-flops tipo T. Que son un divisor de frecuencia. Entonces, como en definitiva un contador, si uno lo mira de derecha hacia izquierda, o sea, del bit menos significativo del contador hacia los bits más significativos, uno observa rápidamente que la velocidad de cambio digamos, decrece a la mitad a medida que avanzamos hacia los bits más significativos. Por lo tanto, si nosotros enganchamos flip-flops tipo T, dado que cada flip-flop tipo T divide la frecuencia por 2, entonces vamos a poder, enganchando flip-flops tipo T, generar contadores binarios que cuentan potencia de 2.

Dado que módulo 4 es una potencia de 12, podría emplear esa técnica para este caso. Después usamos otra técnica que si bien la aplicamos para un código de salida más complejo como el código GREY y un módulo que no es la potencia de 2, módulo 10, empleamos una técnica que consistía básicamente en ver de dónde íbamos, a dónde queríamos llegar en cada cuenta, y después encontramos, aplicando la ecuación de la fifra de tipo D, las tablas de las tablas de las salidas Q y las entradas D, D, para que en cuen, digamos, salidas cuen instante N, entradas D instante N, que equivalen a las salidas cuen instante N más uno, para luego, minimizando esas expresiones, llegar al circuito del contador.

Bueno, ahora vamos a hacer una tercera versión de cómo se puede diseñar un contador, que es utilizando la metodología, o sea, haciéndolo con máquinas de estados. con la metodología que vimos. Por lo cual, lo primero que vamos a tener que hacer es, ¿qué? ¿Cuál es el primer paso de la metodología? El diagrama de estados. Entonces, arrancamos. El estado inicial...

## 00:05:10 – 00:10:12

¿Qué va a suceder en el estado inicial? Si viene un cero, ¿qué hago? Porque a diferencia, digamos, en principio, el diseño de las máquinas de estado, ¿consideran qué? Consideran entradas. ¿Pero los contadores tienen entrada? No. Por lo tanto, en realidad, lo que va a suceder es que este... Si este es el estado cero, pongámosle... Voy a pasar al estado 1. En realidad, ¿en qué caso? ¿Con qué entrada?

Con cualquiera. No, el clock no es una entrada. El clock es una sincronización del sistema. Como estamos contando siempre, acá contamos clock. En este caso. Después vamos a hacer un ejemplo que no cuenta clock. Pero aquí no me va a importar la entrada. Voy a ir al estado 1, ¿con qué salida? Bueno, acá tengo que definir si cuento de dónde venía o a dónde voy. Vamos a contar, por ejemplo, a dónde voy. Perdón.

Vamos a hacerlo para codificar. Entonces, con cualquier entrada doy la salida 1. después en el estado E1 con cualquier entrada voy a ir al estado E2 y la salida va a ser 2 y después voy a ir al estado 3 con cualquier entrada y la salida va a ser 3 y finalmente Voy a volver al estado cero con cualquier entrada con salida cero. Entonces, yo cuento. 1, 2, 3, 0. 1, 2, 3, 0. 1, 2, 3, 0 en forma cíclica.

Este es un contador cíclico, cuenta siempre lo mismo. Módulo 4. La diferencia de diseño con lo que vimos aquella vez es que acá, para poder aplicar la metodología de máquinas de estado, tengo que conseguir una entrada. Pero la entrada en realidad es una entrada ficticia que no me importa el valor que tenga esa entrada. Y si todo esto resulta consistente, la entrada no va a aparecer en el circuito final. Lo que estamos esperando que suceda es que esa entrada que esté considerando no aparezca. Pero los efectos del diseño aplicando la metodología, tengo que usarla.

Porque las máquinas de estado, en principio, tienen entrada. ¿Se entiende eso? ¿Sí? Bueno, entonces, este es el primer paso de la metodología. ¿Cuál es el siguiente paso? La tabla de estados. Tabla de estados. Perfecto. estado actual entrada estado siguiente salida entonces del estado CE0 Con cualquier entrada voy al estado E1 y la salida es 1.

Del estado E1 con cualquier entrada voy al estado E2 y la salida es 2. En el estado E2 con cualquier entrada voy al estado 3 con salida 3. Y finalmente... En el estado 3 con cualquier salida voy al estado 0 con salida 0. Esa es la tabla de estados equivalente al diagrama de estados que hicimos. ¿Si? Bien. ¿Cuál es el próximo paso de la metodología? Codificar, perfecto.

¿Qué tenemos que codificar acá? Tenemos que codificar los estados y las salidas.

## 00:10:12 – 00:15:12

La entrada en realidad como es indiferente, no tengo, la codifico 0 a 1 si quieren. Entonces, ¿cuántos bits preciso para codificar los estados? 2 bits. Y voy a decir que 00 es E0, que 01 es E1, que 10 es E2 y que 11 es E3. O sea, no fui demasiado original. Y también las salidas. La salida 1 es 01, la salida 2 es 10, la salida 3 es 11 y la salida 0 es 00. Tampoco demasiado original.

¿Cuál sería el próximo paso en la metodología? ¿Qué tenemos que hacer ahora? Bueno, muy bien. Determinemos el número de flip-flops. ¿Cuántos flip-flops tenemos? Dos, porque corresponde a los dos bits que preciso para codificar los estados. Perfecto. Ya tengo el número de flip-flops. Vamos a usar flip-flops tipo D. Ya lo voy aclarando desde ahora, aunque lo vamos a precisar un poquito más adelante. Siguiente paso de la metodología. Tengo que transformar la tabla de estados en qué?

En la tabla de transiciones y salidas. Esa tabla de transiciones y salidas corresponde a esta misma tabla usando la codificación y ya considerando que los estados van a ser, digamos, las salidas del FIFLOB. O sea, que preciso Q1 en N, Q0 en N. Tengo la entrada E, tengo Q1 en N más 1, Q0 en N más 1 y tengo la salida que va a ser S1, S0 porque la salida también precisa dos bits para codificarse. Voy a tener que generar dos tablas de verdad, una para el bit menos significativo y otra para el bit más significativo.

Perfecto. Entonces, para el estado 0, 0 y tanto para 0 o para 1, ¿qué va a suceder con Qn más 1, Qn más 1 y Qn más 1? Va a ser 0, 0... Perdón, no. 0, 1 en ambos casos. 0, 1... 0 1 y esto va a ser la salida es 1 o sea que es 0 1 para el estado 0 1 también para 0 y para 1 voy a tener 1 0 1 0 1 0 1 0 para el estado 1 0 y las entradas 0 y 1 voy a tener que ir al 1 1, al 1 1, salidas 1 1, 1 1 y para el estado 1 1 también para el 0 y para el 1 como entrada tengo que ir al 0 0, al 0 0 con salida 0 0, 0 0.

Esa es la tabla de transiciones y salidas, que ahora precisamos en convertirla en las tablas de verdad, porque eso no es una tabla de verdad debido a qué circunstancia. Aparece la misma variable en diferentes tiempos, la variable es cus, cus1 y cus0, con lo cual no puede basar tablas de verdad con variables que están evaluadas en distintos momentos del tiempo. ¿Qué tengo que hacer para poder llegar a las tablas de verdad? Usar la ecuación del free flop, que dije que es el free flop tipo D, con lo cual, ¿qué ecuación estoy usando? D sub n es Q sub n más 1, o sea... El valor que yo quiero tener en el futuro es lo que tengo que presentar ahora en la

## 00:15:12 – 00:20:12

entrada. Y entonces esto básicamente lo que me dice es que esto que está acá es d sub 1 sub n y esto que está acá es d sub c sub n. ¿Qué otra cosa podría llegar a necesitar para transformar la tabla de transiciones y salidas en las tablas de verdad? Agregar las situaciones que falten, que podrían darse por combinaciones de entrada no existentes, por codificación o por situaciones del problema, o estados no existentes por codificación. En este caso, ¿se da esa situación? No, tenemos todas las combinaciones posibles de estados, de codificación de estados consideradas, todas las combinaciones posibles de entradas consideradas, todo vale siempre, entonces ya las tablas de verdad ya se pueden deducir rápidamente.

Este es el caso capaz más sencillo en el cual yo me salté un paso, que es lo que comentábamos el otro día. Nosotros nos podemos saltar un paso porque este paso es evidente, o sea, es simplemente cambiar el nombre a las columnas. ¿No? Entonces, esta es la tabla de transición y salidas con las qn más 1 y cuando le comí el nombre a las columnas y coloco la ecuación del flip-flop y los dejo en d, en instante n, tengo las tablas de verdad de este circuito. Próximo paso, aplico Carnot para minimizar esto. Son funciones de cuantas variables.

Son tres variables q1, q0 y e. Entonces vamos a hacer por ejemplo la función que me da d1. La función que me da d1. Esto es q1, esto es q0 y esto es e. Bien, D1 tiene unos en 0 1 0, 0 1 0 y 0 1 1 y tiene unos en 1 0 0, 1 0 0 y 1 0 1. Bueno, ¿cómo minimizo esa función? Tengo que considerar rectángulos de cuánto? De 2. Este es uno de ellos.

Este es el otro de ellos. Por lo tanto, D sub 1 es este de acá, que viene a ser Q1 techo Q0. Y este de acá que viene a ser Q1 Q0 techo. ¿Ok? ¿Cuál es la primera observación que podemos hacer del resultado que hasta ahora hemos obtenido con D1? ¿Qué variable no interviene ahí? E. La variable E no está.

Lo cual es consistente con el hecho que dijimos que los contadores no tienen entrada. Bueno, si hacemos las cosas bien, ¿qué debería suceder? que ninguna aparezca. Vamos a chequearlo con D0. Vamos a hacer D0. Bien, D0 tiene un 1 en 0, 0, 0 y en 0, 0, 1. Y después tiene 1 en 1, 0, 0. 1, 0, 0. Y en 1, 0, 1. 1, 0, 1.

Perfecto. ¿Cómo minimizamos la expresión de D0? Bueno, primero decime qué rectángulo. Perfecto. hago acá 1 de 4 con los extremos las dos columnas extremas y aquí la

## 00:20:12 – 00:24:39

única que no cambia es q0 y está negado bien ¿Hacemos las salidas ese 1 y ese 0? No, porque son lo mismo. No tenemos necesidad, simplemente basta mirar que son lo mismo. ¿Eso por qué? En realidad porque yo conocía el final de la historia y numeré las salidas para que pasara eso. Porque ¿qué hice en realidad? Si se fijan en el diagrama, yo puse como salida el estado de destino. Al poner como salida el estado de destino, en realidad estoy haciendo una máquina de Moore.

Pero no importa. La cuestión es que siempre hay... A ver, lo comentamos simplemente para que ustedes tengan el conocimiento de eso. Siempre hay como codificaciones óptimas las cosas, o sea, que permiten minimizar más, permiten hacer cosas más simples o que queden cosas iguales si uno se fija en ese tipo de detalles. Sí, pero ahí te queda complicado porque no te queda tan directo, te queda una ecuación más complicada. Si quieres hacerlo vas a ver que es más complicado. Así es muy sencillo porque las salidas quedan igual que los estados, igualito. que los d, porque los d son en estado siguiente.

La salida termina siendo en estado siguiente, entonces la ecuación es exactamente la misma. Bien, y bueno, simplemente lo que resta es el último paso, que básicamente consiste en dibujar esto. Tenemos aquí las entradas de Clock. Y en Q1 tengo que poner una OR. La entrada D. Esta es la entrada de Clock. Esta es la entrada de Clock. Que son dos ANDs. Y una es Q1 negado. Q0 y el otro es Q1 con Q0 negado.

Y finalmente en el de este de acá tengo que poner QCO negado. O sea que lo tomo por acá y lo ingreso acá. Ese circuito es el contador módulo 4. Bien, ¿se entendió? ¿Sí? ¿Preguntas?

## 00:25:50 – 00:30:45

Bueno, el siguiente ejemplo que vamos a hacer es otro contador. A diferencia del anterior que es un contador que no tiene entradas, este contador sí tiene una entrada porque lo que busca es contar las transiciones de 0 a 1 que existen en esa entrada. Entonces no va a avanzar solamente con el reloj del sistema, con el reloj de sincronización, sino que va a avanzar en función de los cambios que haya de 0 a 1 en la señal, en la variable de entrada. Entonces vamos a hacer un contador de transiciones. También en binario. Y también módulo 4. Una aclaración.

Este contador en las notas está mal. No está bien resuelto. Porque no cuenta transiciones. O sea, cuenta la cantidad de ciclos en que, en lo que están las notas, cuenta la cantidad de ciclos en la cual la entrada está en 1. Pero lo que nosotros queremos hacer es un contador de transiciones de 0 a 1. ¿OK? Entonces, vamos a arrancar de vuelta el estado E0. Y ahora sí tenemos que analizar qué pasa en función de las entradas que lleguen, el valor de entrada, porque ahora sí yo estoy contando transiciones. Vamos a suponer que el estado inicial Llegué o estoy ahí esperando que ocurra la primer transición de 0 a 1.

Por tanto, si en estado inicial llega un 0, ¿qué voy a hacer? Vuelvo a quedarme en el mismo estado. O sea que con un 0... Yo me quedo ahí y en principio no cuenta. Siguiendo el E1, ¿qué sucede? Voy a ir al siguiente estado, el E1. Y ahí, ¿con qué salida? ¿Con qué salida? Ahí voy a contar 1 porque sucedió la primera transición entre 0 y 1.

¿Qué sucede si estando en el estado 1 viene un 0? ¿Tengo primero que hacer qué? No. Yo conté acá. Podría haber contado cuando bajara, pero conté cuando subía. Un contador ascendente, dice. ¿No? Conté acá. Y ahora estoy en este estado. ¿Yo qué tengo que esperar ahora que suceda?

Tengo que esperar que cambie de vuelta a cero. Razonémoslo por ahí, entonces. Si tengo que esperar que cambie de vuelta a cero, si viene un 1, ¿qué hago? me quedo esperando dando la misma salida, ¿verdad? Y recién cuando venga un cero, voy a pasar al siguiente estado. ¿Y con qué salida? También con uno, porque todavía no llegó una segunda transición de cero a uno. estando en el estado E2 ahora ¿qué sucede si viene un 0? me quedo ¿por qué? porque estoy esperando que venga un 1

## 00:30:56 – 00:35:54

cuando viene un 1 Me cambio y ¿qué sucede? La salida. Ahí pasa a ser 2. Si ahora estando en el estado E3, viene un 1, ¿qué sucede? Me tengo que quedar en el mismo estado, manteniendo la salida en 2. y si viene un si viene un cero me cambio de estado manteniendo la salida 2 y este resolvimiento se sigue repitiendo ahora como cambia el cero si viene un cero me quedo en este estado y si viene Y si viene un... ¿Qué tiene que venir ahora?

0, un 1. Si viene un 1, ¿qué sucede? Paso al siguiente estado y doy salida 3. Acá si viene un 1, me quedo en este estado con salida 3. Si viene un 0, cambio de estado con salida 3. Estando en el estado 6, si viene un 0... Me quedo en el estado manteniendo la salida en 3. Y si viene un 1, me paso al estado siguiente. ¿Con qué salida? 0. En el E7, si viene un 1, me quedo con salida 0.

Y si viene un 0, me cambio de estado con salida 0. Entonces la forma de esta maquina de estado es siempre la misma, es repetitivo. Es decir, cuando llega un 1, estando en un 0, estoy en un estado que estoy, digamos, alcancé ese estado por haber tenido un 0. Me quedo en ese estado con 0 hasta que aparece un 1, cambio de estado y aumento la cuenta. En ese nuevo estado me quedo en ese estado mientras esté un 1 manteniendo la cuenta y si viene un 0 paso al siguiente estado manteniendo la cuenta y me quedo en ese estado en 0 mientras venga 0 manteniendo la cuenta y cambio de vuelta, incremento el contador cuando llegue al 1.

Fíjense en que la salida se mantiene en el mismo valor durante dos estados y dos transiciones. ¿Sí? ¿Se entendió cómo hicimos el diagrama de estados? ¿Se entiende el funcionamiento de la máquina? ¿Sí? Bueno, siguiente paso. Tenemos que hacer la tabla de estados. Ya está el estado como siempre, es el estado actual. La entrada. El estado siguiente. Y la salida.

Bien, en el estado E0 puedo tener entrada 0 y entrada 1. El estado siguiente va a ser E0 y E1. La salida es 0 y es 1, ¿verdad? Perdón, la salida es 0 y es 1 acá. Estando en el estado E1. Para entradas 0, 1.

## 00:35:57 – 00:40:56

Bien, si la entrada es 0, paso a E2. Si la entrada es 1, me quedo en E1. Y en ambos casos la salida es 1. Para el estado E2. 0, 1. Tengo... Con 1 voy a E3. Y con 0 me quedo en E2. La salida es 1 en este caso y es 2 en el siguiente. En el estado 3... también para la entrada 0-1 en estado 3 con 0 voy al estado 4 y con 1 me quedo en estado 3 y la salida en ambos casos es 2 en estado 4 con 0-1 Con 0 me quedo en el estado 4.

Con 1 avanzo al estado 5. Acá es 2 y acá es 3. En el estado 5. Con 0 o 1. Estado 5. Con 0 me voy a E6. Con 1 me quedo en E5. Aquí es 3 y aquí es 3. En el estado 6. Con 0 y 1. Con 0 en el estado 6. Me quedo en E6.

Y con 1 voy a E7. Aquí es 3 y aquí es 0. Porque es cíclico el contador, ¿no? Y en E7 finalmente, con 0 o 1, con E7 con 0 voy al estado 0 y con 1 me quedo en E7 y en ambos casos es 0 la salida. estamos de acuerdo con que esta es la tabla de estados de esta máquina si bien cuál es el siguiente paso en la metodología codificar tenemos que codificar estados entradas y salidas Como que la entrada ya está codificada, 0 a 1, porque lo que queríamos justamente es contar transiciones de 0 a 1, con lo cual ya está.

Tenemos que codificar los estados. ¿Cuántos estados tenemos? 8. Por lo tanto, ¿cuántos bits precisamos para codificarlos? 3. Entonces vamos a usar es 0, es el 0, 0, 0. E1 es el 0, 0, 1 y así hasta que el E7 es el 1, 1, 1. Perfecto. ¿Qué más tenemos que codificar? Sí.

Sí. Sí, sí, sí. ¿Sabes alguna vez que veas que una codificación te puede ayudar para simplificar? A veces, por ejemplo, yo que sé, codificar alguna otra cosa te ayuda, pero... En general, cuando vos codificás, codificás en binario. Y codificás siempre con la mínima cantidad de bits. ¿Las salidas cómo codifico? Nuevamente, lo clásico, ¿no? El 0 es el 0, 0.

El 1 es el 0, 1. El 2 es el 1, 0. Y el 3 es el 1, 1. Lo obvio. ¿Cuántos flip flops precisamos?

## 00:40:59 – 00:46:00

Son tres flip flops porque los estados son de tres bits. Tres flip flops y vamos a usar flip flops tipo D. Sí. A ver. ¿Tú estás preguntando en el examen o estás preguntando en general? A ver, el compañero acá pregunta si se equivoca y en vez de usar el mismo tipo de, usa otro tipo de flip-flops. Si estamos hablando de una prueba, o sea, vos tenés que usar el tipo de flip-flops que nosotros te pedimos que uses. Se pone en la letra eso. Si no dice nada la letra, sos libre de elegir el flip-flop que más te guste. Y hay una cosa importante que ya dejemos establecida.

Cuando pedimos hacerlo con flip-flops tipo JK, no vale hacerlo en D y después construir un D con JK. No vale. ¿Y ustedes por qué piensan que no vale eso? Porque en realidad, a ver, es cierto que te ahorras trabajo, pero ¿a costa de qué? De eficiencia. Porque el circuito que vas a obtener es más complicado que el que obtendrías con el JK. ¿Y por qué es esa razón? ¿Por qué pasa eso? Por la cantidad de X en el JK.

que simplificas más el circuito. Entonces, eso no vale, ya que quede claro. Pero después, lo que preguntaba el compañero, en principio, si la letra no dice nada, elegís el que te guste más. Pero normalmente nosotros ponemos en la letra del ejercicio, ponemos con qué flip-flop queremos que lo haga. Bien. Entonces son tres flip-flops y establecimos que en este caso vamos a usar flip-flops tipo D. Siguiente paso. ¿Qué tenemos que construir en base a lo que hemos hecho hasta ahora? Las tablas de transiciones y salidas. Ahora sí precisamos una tabla.

Y la tabla es... Q3N, perdón, Q3 no, no, no, no, es 3 bit más. Q2N, Q1N, Q0N. La entrada E. Q2N más 1, Q1N más 1, Q0N más 1. S1, S0. Perfecto. Y acá tendremos que poner 0, 0, 0, 0. 0, 0, 0, 1. 0, 0, 1, 0. 0, 0, 1, 1.

0 1 0 0 0 1 0 1 0 1 1 0 0 1 1 1 1 0 0 0 1 0 0 1 1 0 1 0 1 0 1 1 1 1 0 1 0 1 1 0 1 1 1 1 0 y 1 1 1 1 1 2 3 4 5 6 7 8 1 2 3 4 5 6 7 8 creo que están todos bueno Y ahora veamos. Acá va E0, o sea que es 0 0 0, salida 0 0. En el 1 va E1, 0 0 1, 0 1. En el 0 0 1 0, que viene a ser E2, va el 0 1 0, salida 0 1.

Y aquí va el 0, 0, 1. Salida 0, 1.

## 00:46:01 – 00:51:01

Y aquí en estado 2, en 0, va el mismo estado 2. Con salida 0, 1. Aquí en el estado 2 con salida 1 me voy al 3. Con la entrada 1 me voy al 3. Con 0, 1, 1. Salida 1, 0. con el 0 1 1 0 que esto es estado 3 0 voy al 4 1 0 0 salida 1 0 con 0 1 1 me queda en el mismo lugar me quedo en el 0 1 1 salida 1 0 en el estado 4 con la entrada 0 me quedo en el estado 4 con la misma salida y con entrada 1 me voy al estado 5 con salida 1 1 en estado 5 si llega un 0 me voy a estado 6 1 1 0 con la misma salida en estado 5 con un 1 me quedo en el 5 con la misma salida en estado 6 si viene un 0 me quedo en el 6 Con salida 1, 1 y si viene un 1 me voy al 7 con salida 0, 0.

Estando en el 7 si viene un 0 me voy al estado 0 con salida 0 y si viene un 1 me quedo en el 7 con salida 0, 0. Entonces pasamos de la tabla de estados que está allá a la tabla de transiciones y salidas que resulta de aplicar la codificación que hemos elegido para estados, entradas y salidas a la tabla de estados. Y hacemos aparecer las variables Q que son la salida de los freeflops que hemos elegido, freeflop tipo D. para almacenar el estado, que son tres, y dado que se trata del estado actual, el estado siguiente, la variable va a estar en dos momentos del tiempo distintos. En el momento n y en el momento n más uno. ¿Se entiende?

¿Sí? Bien. ¿Cuál es el próximo paso? pasar a tabla de verdad. ¿Y cómo hacemos para pasar de la tabla de transiciones y salidas a la tabla de verdad? Uso dos cosas. Uso la ecuación del free-flop que estoy usando, en este caso la ecuación del free-flop tipo D. Y lo otro que tendría que hacer, no es el caso, tendría que completar todas las combinaciones posibles de las codificaciones, de las Q y las E. Acá todas las combinaciones posibles están cubiertas en la propia tabla de transiciones y salidas, con lo cual este es otra vez un caso sencillo donde básicamente esto es de 2 en N, esto es de 1 en N y esto es de 0 en N. O sea, la tabla de verdad es exactamente igual a la tabla de transiciones y salidas.

Repito, no siempre ocurre. Y hay dos casos obvios en que esto no ocurre. Uno, obvio cuando la cantidad de estados es menor que la cantidad de códigos binarios que uso para representarlo. O sea, si tengo seis estados, preciso tres bits y hay dos codificaciones que no uso. Algo parecido podría pasar con las entradas, como ya dijimos. O sea, nos faltan cubrir, o sea, tenemos casos de codificación, o sea, tenemos elementos de codificación usados. ¿Y cuál es el otro en el cual no es directo transicionar de esta tabla de transiciones a la tabla de verdad?

¿Qué caso? O por lo menos no es tan directo. Exacto. Cuando uso JK, la ecuación del free flow JK es más compleja y si bien nosotros usamos una versión simplificada para estos casos,

## 00:51:03 – 00:56:02

hay que pensarla más, ¿no? Y además, cada columna cubo N más 1 se convierte en dos columnas, J en N y K en N correspondiente. Entonces no es tan directo, porque además empiezan a aparecer X en algunos lugares y aplicando aquella regla que vimos de para pasar de esto a esto, necesito poner 0 en K y X en J y todos los casos que vimos el otro día. Pero como acá estamos usando FIFOP tipo D, es la versión sencilla de esta problemática y no tengo necesidad de explícitamente hacer la tabla de verdad a partir de la tabla de transiciones, simplemente la convierto. ¿Ok? Nuevamente, mi consejo es que salvo en estos casos que estamos considerando aquí, que son el flip flop tipo D y tengo cubierto todas las combinaciones, ustedes traten de hacer la tabla de verdad y en particular cuando es con JK, mi recomendación es háganlo siempre porque si no se van a equivocar.

A memoria, Pasar de acá a las tablas de verdad con JK es muy complicado. ¿OK? ¿Preguntas? Bueno, ¿qué hacemos en el próximo paso? Ya tenemos las tablas de verdad. Hacemos los kernels. Bueno, vamos a ver, por ejemplo, el Carnot correspondiente a Q2, perdón, a D2. Acá tenemos que son Carnot de cuatro variables, porque tenemos tres Q y un E. Esto es Q2, Q1, Q0, E.

Vamos a ver. Q2 tiene un 1 en 0, 1, 1, 0. Tiene un 1 en 0, 1, 1, 0. 1, 0, 0, 0. 1, 0, 0, 0. En 1, 0, 0, 1. 1, 0, 0, 1. En 1, 1, 1, 0. 1, 1, 1, 0. En 1, 1, 0, 1. 1, 0, 1, 1.

En 1, 1, 0, 0. En 1, 1, 0, 1. Y finalmente en todos 1. Repasemos. 0, 1, 1, 0. 1, 0, 0, 0, que es este. 1, 0, 0, 1, que es este. 1, 0, 1, 0, que es este de acá abajo. 1, 0, 1, 1, que es este de acá. 1, 1, 0, 0, que es este de acá. 1, 1, 0, 1, que es este de acá.

y el 1111 que es este de acá. Perfecto. Esto es D2. Bien. ¿Cómo minimizamos esto? Agarramos estos cuatro Agarramos estos cuatro. Agarramos estos cuatro. ¿Y este? Este está frito. No tengo cómo agarrarlo. Si no es con un rectángulo de uno solo.

Un cuadradito. Bien, entonces veamos. Este vertical es Q2. Q1 techo. Este de acá es Q2, el cuadrado de arriba, digamos Q2, Q0, techo. El del medio es Q2, E. Y este solito es Q2, techo, Q1, Q0,

## 00:56:04 – 01:01:05

E, techo. Vamos a ver como ejemplo S0 también. No vamos a hacer todos porque es definitivo esto, ¿no? Bien, ese 0 tiene unos en 0001, 0010, 0011, 0100, 1001, 1010 1011 1100 Y sería esto. Repasemos. Tiene 1, 2, 3, 4, 5, 6, 7, 8. La cantidad está bien.

Arranquemos por este de acá. Dijimos 0001, 0001, está bien. 0010, 0010, está bien. 0011, 0011, muy bien. 0100, 0100 es este de acá. Después 1001, 1001 es este de acá. 1010, 1010 es el de abajo. 1011 es este de acá. Y 11001100 es el de arriba. Bueno, ¿cómo minimizamos esto? Tenemos estos cuatro de acá, estos cuatro de acá y los dos de arriba.

Bien, los cuatro de abajo son básicamente Q1 negado, Q0. Los cuatro del medio son Q1 negado, E. Y los dos de arriba son Q1, Q0 negado, E negado. Bueno, faltan hacer otros tres Carnot, que son más o menos la misma idea y después hay que dibujar el circuito, que es lo que falta. ¿Se entiende más o menos cómo es la metodología entonces? Vieron que esto es muy sistemático, es muy... lo que hay que tener es cuidado.

O sea, hay que tener cuidado cuando se hacen las tablas, hay que tener cuidado

## 01:01:05 – 01:06:06

cuando se pasan a los carnos, simplemente para no cometer errores, además. Es un tema de prolijidad esto, ¿no? Pero es sistemático. Uno hace esto y siempre se llega. No hay que pensar mucho. No piense, haga. Just do it. Parece un aviso de zapatos deportivos. ¿Alguna pregunta de esto? ¿De este ejemplo? Sí. Si sacáramos la condición de módulo 4.

El compañero acá pregunta, ¿qué pasa si sacamos la condición de módulo 4 si esto sigue hasta el infinito? A ver, si alguien se anima a responderle al compañero. ¿Qué les parece a ustedes? Claro, a ver. Lo que acaba de decir el compañero que es no se puede resolver. ¿Y por qué no se puede resolver? ¿Por qué? Porque no podés ir al infinito. O sea, ninguna máquina de estados te va a hacer ir al infinito. O sea, vos no podés poner un contador que no tenga tope. Si vos podés un contador sin tope, no lo podés construir.

O sea, que siempre va a ser módulo algo. Que sea un módulo binario como este, un módulo de potencia de 2 en realidad, lo que te genera es... Simplicidad en convertir de la tabla de transiciones y salidas a la tabla de verdad, porque si es potencia de 2, sabés que están todos los códigos cubiertos. Y la tabla de verdad es directamente la tabla de transiciones y salidas convertida con el filtro de tipo D. Si vos contás módulo otra cosa, bueno, está ahí. Tenés que pasar de la tabla de transiciones y salidas a la tabla de verdad, completando lo que te falta. El modo definitivo es la cantidad de cosas que vas a contar.

¿Y hasta dónde vas a contar? Y todos los contadores tienden a ser cíclicos. Tienden a ser cíclicos. Capaz que una pregunta también podría ser, si no quisieras ser un contador cíclico, Claramente, con los contadores que hemos hecho hasta ahora, el contador, digamos, en particular con el primer contador de todos, con el que se ha construido un feedflow tipo T, ¿podemos construir un contador no cíclico? Está bien, pero mi pregunta es, ¿con el T eso se puede hacer? No, la respuesta efectivamente es no. ¿Por qué no? Yo dije flip-flops tipo T, o sea, contadores binarios con el flip-flop tipo T. Es lo que vimos el primer método 2.

¿Se pueden construir que no sean cíclicos? Estoy de acuerdo con la respuesta. No estoy de acuerdo con la justificación porque todavía no la escuché. La respuesta es no. ¿Por qué no? Exactamente. El free flow tipo T siempre divide la frecuencia, con lo cual no puedo hacer otra cosa que eso. Podría ser un truco... que consistiera en detectar cuando llegué a la cuenta definitiva que quiero llegar y hacer qué. ¿Qué podría llegar a ser como un truquito ahí?

No, no toques la señal del reloj mejor. No, eso es cambiar el reloj. ¿Qué les parece cambiar T de 1 a 0? ¿Qué sucede si yo le cambio el valor de la entrada del frijol tipo T a 0? ¿Qué hace el frijol T cuando su entrada vale 0? No cambia. Entonces yo podría de alguna forma detectar a través de un comparador cuando llego a la cuenta que quiero y

## 01:06:07 – 01:11:07

con la salida de ese comparador, digamos, afectar la entrada T para pasar la cero, solamente en ese caso. ¿Bien? Esa es una forma trucosa de hacerlo con el frío tipo T. ¿Y cómo lo haríamos acá? Con este diseño construido en base a máquinas de estado. ¿Cómo haríamos un contador no cíclico? Exacto. Lo que haría en este caso particular es cuando llegué a la cuenta de 3 ¿No? Tendría, en realidad, cuando llego a la cuenta de cero, que es la cíclica, capaz que para razonarlo mejor deberíamos haber arrancado en otra condición.

¿No? Yo tengo que contar cuatro cosas. Yo acá llego a contar cuatro cosas, en realidad, ¿cuándo? Si yo arranco que este es el estado inicial, llego a contar uno, dos, tres. Cuando pongo este cero es que estoy contando el cuarto, ¿no? ¿Estamos de acuerdo? ¿Qué tendría que hacer para que este no sea cíclico? Este volverlo al estado 6 y el estado 7 no existe. Y en estado 6 con 0 salgo con 3, me quedo con 3 y con el 1 también me quedo con 3.

Cambio esta transición y en vez de ir al nuevo estado me quedo en el mismo estado dando la misma salida, siempre. Si viene un 0, doy 3. Si viene un 1, doy 3. Entonces, quedé trancado siempre en el mismo estado. Eso convierte ese contador en un contador no cíclico. Conté hasta ese lugar. ¿Se entendió? ¿Sí? ¿Alguna otra pregunta? bueno ahora vamos entonces a encarar otro ejemplo Y vamos a salir un poco de este mundo de contadores, de reconocer secuencias.

Recuerdan que la otra vuelta hicimos una máquina de estados que reconocía secuencias. Y vamos a pasar a tratar de modelar otros tipos de sistemas, otro tipo de situaciones. Y vamos a ver cómo construir un controlador de ascensor. La primera aclaración es que vamos a hacer un controlador ascensor muy simplificado, un modelo recortado por todos lados, al cual le va a faltar mucho para hacer un controlador en serio.

O sea, no piensen que de aquí salen a hacer la competencia OTIS, ¿no? O sea, no va a suceder. La segunda aclaración que solíamos hacer en este curso, cuando llegamos a este punto, era que tampoco era el controlador de ascensor de facultad, antes que nos cambiaran, ahora están mucho más modernos, pero los que vivimos en la etapa anterior, uno era una caja de sorpresas, uno entraba a ascensor, apretaba un botón y a algún lado iba, ¿no? Con suerte abría la puerta en el piso que uno quería, se tiraba y ya está, entonces ahí ya listo, ¿no? Entonces, aclaramos que estábamos haciendo un controlador determinista, determinístico.

No un controlador random como tenía el ascensor que tenía la facultad antes del cambio, antes de la reforma.

## 01:11:09 – 01:16:13

Entonces, ¿en qué consiste el modelo de este ascensor? Este controlador ascensor. Bueno, yo voy a controlar dos cosas. Yo voy a controlar el encendido del motor de ascensor. O sea, si tiene que girar o no tiene que girar. Y voy a controlar el sentido de giro para hacer que el ascensor suba o baje. En mi modelo, simplificado y absoluto, este ascensor tiene solamente tres pisos. Es un ascensor que recorre planta baja, primer piso y segundo piso. Es un ascensor que solamente vamos a considerar para nuestro análisis la botonera interna de la caja de ascensor, la que yo uso cuando subo el ascensor y toco el piso que quiero ir.

No vamos a modelar los botones de los pisos, los de llamada, digamos, del piso. Solamente vamos a modelar lo que pasa cuando el usuario sube y aprieta un botón para ir al piso deseado. Tampoco nos vamos a preocupar de modelar la llegada al piso y el frenado del ascensor. Vamos a suponer que eso mágicamente sucede. Un controlador en serio se encarga de eso. Y en particular se encarga de acelerar a la velocidad adecuada y cuando está llegando frenar despacito para que la gente no salte y todo eso. Todo eso lo vamos a obviar. Vamos a hacer un modelo muy simple que tiene por objetivo básicamente ilustrarlos de cómo nosotros podemos usar esta herramienta de máquina de estados para modelar cosas que no son secuencias de bits.

En definitiva, lo que hemos visto ahora son contadores, que son secuencias de bits, o reconocimiento de secuencia, que nuevamente son secuencias de bits que quiero hacer un macheo de patrones, un reconocimiento de patrones. El objetivo de esto es, bueno, aplicar esta misma metodología de la máquina de estados para diseñar circuitos que están modelando otra cosa, una cosa que está alejada del reconocimiento de patrones o está alejada de la generación de secuencias, que es lo que estuvimos viendo hasta ahora. Bueno, entonces, aquí vamos a de vuelta a aplicar la misma metodología que hemos visto, la metodología del curso. Por lo cual, lo primero que tenemos que hacer para construir el circuito que va a funcionar como controlador de ascensor, ¿qué es?

Tenemos que hacer el diagrama de estados que modele esta realidad, la máquina que quiero construir. Y acá entonces empieza a tener algunas variables un poco más, digamos, tengo que pensar un poco distinto, encarar un poco distinto. Lo primero que tengo que preguntarme acá es ¿Cuáles son los estados de esta máquina? ¿Qué piensan ustedes? Si ustedes tuvieran que diseñar este controlador, ¿qué estados elegirían? Exactamente. El compañero dice que elegiría como estados En definitiva, el piso en el que está. Porque conociendo el piso en que está, cuando la persona sube y aprieta un botón, ¿yo voy a saber qué?

¿Voy a saber primero? Bueno, uno podría pensar que la persona que sube en el primer piso y aprieta primero, bueno, no está totalmente en sus cabales y podríamos considerar que ese caso no existe. Pero bueno, hay gente para todo. Así que vamos a tener que considerarlo. Pero vamos a resolver. Yo entro al ascensor, estoy en el primer piso, aprieto el segundo, el ascensor va a tener que subir y si aprieto para entrar baja, el ascensor va a tener que bajar. Entonces las decisiones de prender el motor y en qué sentido tengo que hacer lo que gire van a estar determinadas por el piso en el que estoy y por la entrada del botón que me aprieta.

Entonces es razonable que el estado sea el piso en el que estoy. entonces voy a tener básicamente tres estados planta baja primero y segundo bien y entonces ahora tenemos que hacer las transiciones y pensar analizar bueno Tengo que ver, estando en cada piso, qué sucede si me aprietan cada botón posible.

## 01:16:13 – 01:20:48

¿Los botones cuáles son? Y coinciden con los botones de estado. Planta baja, primero y segundo. Entonces, si estoy en planta baja y me aprietan el botón de planta baja, ¿qué tengo que hacer? Tengo que quedarme en planta baja. No tengo que hacer nada. Y si yo considero que las salidas, el motor... puede estar en ON o en OFF y el sentido puede ser UP ya que estamos usando el inglés y DOWN ¿Qué salidas tengo que dar en ese caso?

OFF y X porque en realidad Si el motor está apagado, no gira. Con lo cual, definir para qué lado gira no tiene sentido. ¿De acuerdo? Si estando en planta baja, me apretan el botón del primero, ¿a dónde voy? Al primero. Entonces, si apretan el botón del primero, voy al primero. Quiere decir que el motor, ¿cómo tiene que estar? ON y tiene que estar en UP. perfecto y si estando en planta baja me aprieta el botón del segundo que tengo que hacer y tengo que ir de vuelta ahora en este caso el segundo y nuevamente el motor va a estar en ON y va a ser sentido ascendente perfecto con esto hicimos lo de siempre me paré en un estado y consideré que sucede para cada uno de los valores de entrada posibles Ya completé los tres valores de entrada posibles para el estado planta baja.

Tengo que repetir el razonamiento con los siguientes estados, con los demás estados. Sí. Sí, por eso yo dije que la parte, el compañero pregunta si Ascensor ya sabe, entre comillas, que se tiene que mover un piso o dos pisos en función de lo que yo le diga. Sí, la aclaración es que el modelado no incluye el frenado en el piso. Entonces, en realidad, vos si quisieras modelar correctamente esto, vos tendrías que en este caso programar que frene en el segundo, en este caso controlar o programar que frene en el primero. tendrías que activar alguna cosa que haga que el freno se activa en ese momento. Por ejemplo, un tiempo. Por ejemplo, tendrías otros sensores que harían que, llegado el caso, si se activa el sensor del primero, lo hace frenar.

Si se activa el sensor del segundo, lo hace frenar. Este modelo es muy simple para no complicarla. El ascensor es mágico. Sabe cómo frenar en el piso. Bueno, vamos al primero. Estando en el primero, si me apretan planta baja, ¿qué hago? Tengo que prender el motor, pero ir hacia abajo. Si me apretan el primero, me tengo que quedar en el mismo lugar con el motor apagado. Y si me apretan el segundo, Tengo que ir con el motor prendido y hacia arriba.

Entonces ya completé planta baja, primero, segundo. De vuelta tengo las tres posibilidades de entrada, los tres posibles valores de entrada considerados en mi análisis. Completé el estado primero. Me falta el estado segundo. El estado segundo es, si me aprieta en planta baja, voy a planta baja. El motor está en ON y está en un DOWN. tengo que bajar si me aprietan primero voy al primero con el motor en ON y también bajando y si me aprietan en segundo me quedo en el lugar con el motor apagado y no me importa el sentido

## 01:21:25 – 01:26:29

¿Se entendió el diagrama de estados? ¿Sí? Próximo paso de la metodología. Paso a la tabla de estados. Estado actual. Entrada. Próximo estado. Estado próximo. Estado siguiente. Y salida que va a ser el motor y el sentido. Entonces, si el estado actual es planta baja, tengo en realidad tres valores posibles de entrada que es planta baja, primero y segundo.

El estado siguiente es el mismo de entrada. Es planta baja, primero y segundo. El motor está OFF acá, sentido X, ON, UP, ON, UP. Si estoy en el primero... De vuelta las entradas son planta baja, primero y segundo. Los estados siguientes son planta baja, primero y segundo. En el caso de planta baja tengo que prender el motor en ON y voy hacia abajo. En el otro tengo, si voy al primero, me quedo en el primero, estoy con OFF y no me importa.

Al segundo tengo que prender el motor y voy hacia arriba. Finalmente en el estado segundo Tengo de vuelta las tres entradas, planta baja, primero, segundo. El estado siguiente es el mismo que la entrada. Y aquí tengo para la planta baja, prendo el motor y bajo. Para el primero, prendo el motor y bajo. Y finalmente para el segundo, dejo el motor apagado y no me importa el sentido. La tabla de estados simplemente es reescribir la diagrama de estados como siempre en forma tabular. No dice mucha cosa. Siguiente paso de la metodología. ¿Qué tengo que hacer ahora?

Codificar estados, entradas y salidas. Bien. Bueno, ¿cuántos bits preciso para codificar el estado? Dos. Voy a poner planta baja es 00, primero es 01 y segundo es 10. Muy bien. ¿Cuántos bits preciso para codificar las entradas? También 2. ¿Qué codificación les parece usar? La misma. La obvia y la misma.

Bien. Después preciso. Ustedes al off, ¿cómo lo codificarían? Cero y al on en uno. Después al up y al down. Uno y cero. ¿Les gusta así? Bien, está bien. El up para arriba es uno porque igual está. Y el cero es para abajo. Entonces, Con la tabla de estados y la codificación, nos falta decir algo que es obvio, pero que no está de más.

¿Cuánto flip-flops preciso? Dos flip-flops y también vamos a usar tipo D. Entonces, conociendo ahora la codificación, conociendo que tenemos que codificar en dos bits los estados, tengo dos flip-flops para almacenar el estado. y que son tipo D vamos a convertir esta tabla de estados en la tabla de transiciones y salidas que va a ser Q1 en N, Q0 en N

## 01:26:31 – 01:31:31

va a ser la entrada 1 en N, la entrada 0 en N va a ser Q1 en N más 1, Q0 en N más 1 Va a ser motor. Vamos a ponerle M. Usando letras. Va a ser M y va a ser S de sentido. Todo en M. Muy bien. Entonces acá pongo 00. 00. Acá todo 0. 01.

00. estado siguiente aquí es 0 0 salida OFF, 0, sentido no importa. Acá tenemos el 01. Acá la salida es 1 y el sentido es UP. Aquí tenemos 10, salida 1 y UP. En el 01.00 tenemos salida 00. Motor ON y bajo. En el 01.01 Voy al 01 y no tengo motor y no me importa.

En el 0110 voy al 10, prendo el motor y subo. En el estado 2, en el segundo piso con 00 voy al 00, enciendo el motor y bajo. Con 01 voy al 01. enciendo el motor y bajo y finalmente me quedo en el 2 sin prender el motor y no me importa el sentido entonces esa es la tabla de transiciones y salidas donde yo a partir de la tabla de estados y usando la codificación de entradas de estados, entradas y salidas construí las nuevas tablas de transiciones y salidas que me dicen de vuelta el próximo estado de las salidas en función del estado actual y la entrada ok bien Próximo paso en la metodología.

Tengo que construir la tabla de BARD. Efectivamente, como dijo el compañero, tengo que pasar de la tabla de transiciones y salidas a la tabla de verdad. ¿Por qué? Porque ahí lo que tengo en la tabla de transiciones y salidas es la misma variable Q, salida de flip-flops, en dos instantes del tiempo distintos. Eso no puede hacer nada con eso. tengo que llevarlo todo al mismo instante de tiempo. Y eso lo hago usando, ¿qué? La ecuación del flip-flop. Exactamente. Y entonces, voy a tener que los Q en N más 1, para yo tener ese valor de Q en N más 1, tengo que tener ese valor en D, en la entrada D, en instante N.

En este caso tengo que hacer algo más. Tengo estados y entradas, codificación de estados y codificación de entradas que no existen. Por lo tanto, tengo que agregar esas combinaciones para poder decir, o por ejemplo, poder establecer que en esos casos en realidad no me va a importar a dónde voy porque nunca voy a pasar por ellos. Y entonces va a quedar así. Me va a quedar U1, U0, E1, E0. Me va a quedar D1, D0, M

## 01:31:33 – 01:36:31

y S. Y acá me va a quedar 0 0 0 0, 0 0 0 1, 0 0 1 0, 0 0 1 1, 0 1 0 0, 0 1 0 1, 0 1 0, 0 1 1 1, 1, 0, 0, 0. 1, 0, 0, 1. 1, 0, 1, 0. 1, 0, 1, 1. 1, 1, 0, 0. 1, 1, 0, 1. 1, 1, 1, 0 y 1, 1, 1, 1.

Bien. Aquí es... 0 0 0 1 1 0 x x porque el 1 1 como entrada no existe con lo cual no me importa a dónde voy. El 0 1 0 0 es 0 0 0 1 0 1 es 0 1 1 0 y acá de vuelta es x x porque la entrada 1 1 no existe. Acá voy al 0, 0. Acá voy al 0, 1. Acá voy al 1, 0. Y acá de vuelta es x, x. Y finalmente los últimos cuatro son todas x.

Porque en realidad nunca voy a estar en ese estado. El motor acá estaba en 0, acá va a estar en 1, en 1, acá no me importa. Acá está en 1, acá está en 0, acá está en 1 y acá no me importa. Acá está en 1, acá está en 1, acá está en 0 y todo acá no me importa. Y la salida S, acá no me importa. Acá está en 1, acá está en 1, acá no me importa. acá está en 0, acá está en no me importa y acá está en 1, aquí no me importa, aquí está en 0, aquí está en 0, aquí no me importa y en todos los demás tampoco me importa. Y entonces, a partir de la tabla de transiciones y salidas, agregando las codificaciones de estado y de entradas que no existen, o sea que no se usan, construimos la tabla de verdad, que ahora sí tiene un número potencia de dos filas y es una tabla de verdad realmente.

¿Estamos de acuerdo? ¿Sí? ¿Qué viene ahora? Carno. Muy bien. Vamos a hacer, por ejemplo, D1. Bien, D1 tiene un 1 en 0010. 0010. Tiene un 1 en 0110. 0110. Tiene un 1 en 1010. 1010.

Después tiene X en todos los 11. O sea, X acá. Y además tiene X... En todos estos 1, 1, ¿no? En todas entradas 1, 1. Por lo tanto, de 1, ¿cómo lo simplificamos? Agarramos este de 8 y me da que... D1 coincide con E1.

## 01:36:36 – 01:41:37

A ver si adivinan cuánto tiene que dar D0. E0, ¿por qué? Porque, claro, como el estado siguiente es la entrada, va a dar lo mismo. Si quieren lo hacen y se dan cuenta que cumple esa propiedad. Vamos a hacer por ejemplo la salida. Vamos a hacer la salida. Bueno, a salida tenemos 1 en el 0, 0, 0, 1. En el 0, 0, 1, 0. En el 0, 1, 1, 0. Y por ahora nada más.

¿No? Como 1. Después tenemos x en varios lugares. En el 0000 tenemos X. En el 0011 tenemos X. O sea que acá tenemos X en todas estas. Y en todas estas. ¿Y qué más? Y tenemos alguna más también, ¿no? Ahora pasar. Tenemos el 0101.

El 0111 ya está. Y el 10, 10 es acá. Perfecto. Bueno, ¿cómo minimizamos esto? Y tenemos este de 8. A ver, pará, contamos. 1, 2, 3, 4, 5, 6, 7, 8, 9, 10. 1, 2, 3, 4, 5, 6, 7, 8, 9, 10. Creo que están todos. Si uno son 1, 2, 3. Capaz que está en un lugar equivocado, pero chequeemos. En el 0, 0, 0, 0 hay una X.

En el 0, 0, 0, 1 hay un 1. En el 0, 0, 1, 0 hay un 1. Y en el 1, 1 hay una X. Perfecto. En el 0, 1, 0, 0 hay un 0, no hay nada. En el 0, 1, 0, 1 hay una X. En el 0, 1, 1, 0 hay un 1. Y en el 0, 1, 1, 1 hay una X. Después en el 1, 1, todos 1, 1 la columna es entera de X. Y finalmente en 1, 0, 0, 0, 0. Hay un 0, en el 01001 hay un 0 y después hay 2x.

Está bien, es así. Entonces tengo S y después tengo dos opciones de 4, ¿no? ¿Cuáles son? Podría tomar esta o podría tomar esta. Yo qué sé, vamos a tomar esta. Entonces, esto es E1... OR, Q1 negado, Q0 negado.

¿Alguna duda? Para completar este tema, en realidad vamos a dejar por un momento los circuitos secuenciales en sí mismos y concentrarnos de vuelta, ahora que dominamos esto de los diagramas de estado y todo eso, concentrarnos de vuelta en la máquina de estados como herramienta para otro tipo de modelados, como herramienta de modelado en general, si quieren. Fíjense que el concepto de máquina de estados acá lo estamos aplicando

## 01:41:38 – 01:46:38

A modelar máquinas que pretendemos construir con circuitos electrónicos. O sea, que pretendemos construir con flip-flops y con puertas. Pero no es la única utilidad que le podemos dar. Porque podríamos modelar otro tipo de actividades que, por ejemplo, pretenden construir programas. Programas, por ejemplo, ¿qué cosas podemos modelar de la programación con máquinas de estado? Hay dos cosas que son bastante directas de modelar. Y una es muy importante. Que es la interfaz hombre-máquina.

¿Qué se llama la interfaz hombre máquina? Se le llama al conjunto de actividades que el usuario de un programa tiene que hacer los datos que tiene que ingresar, las pantallas que tiene que completar para obtener cierto resultado. Por ejemplo, ¿ustedes son usuarios de cajeros automáticos? ¿Tienen tarjeta y van a los cajeros y demás? Bueno, los cajeros automáticos son se programan en máquinas de estado. ¿Cómo se hace eso? Bueno, se dice, a ver, lo primero que tiene que hacer la persona es introducir la tarjeta. Introducida la tarjeta, yo te digo que el cajeo tiene que leer la banda, no sé cuánto, y a continuación tiene que pedirle el PIN.

Una vez que ingresa el PIN, tiene que chequear contra el en realidad es un poquito distinto, pero simplifiquemos, tengo que chequear contra el centro de cómputo si el PIN corresponde a la tarjeta que leí. Si el PIN es válido, tengo que presentar una pantalla inicial con el menú. Y tengo que darme a esperar una entrada a ese menú. Si el menú es depósito, tengo que pedirle el monto del depósito, tengo que instruirlo para que coloque el sobre y tengo que abrir la puerta del buzón para que coloque el sobre en el buzón. Si me elige la extracción, tengo que pedirle un monto y cuando se completa el monto, tengo que controlar al dispensador de billetes para sacar la cantidad de billetes que requiere el monto ingresado.

En el medio tuve que ir a comprobar si tiene... saldo la cuenta y ese tipo de cosas, ¿no? Pero fíjense que todas esas actividades son secuencias de cosas que tienen que suceder que son perfectamente modelables a través de una máquina de estados. Estoy en el estado esperando tarjeta. Llegó la tarjeta, perfecto. Paso el estado, ingreso PIN. Ingreso el PIN, valido y si valido, hago la transición a presento un menú y quedo esperando por un input del menú. Si presento el menú, me dan un input del menú, en función de a qué entrada me dio, yo voy a estados distintos porque tengo que presentar nuevas pantallas y tengo que hacer cosas.

Y de hecho, la programación de las cajeras automáticas es así. Se dice cuál es la acción, cuál es la pantalla y en función de la entrada, cuál es la próxima pantalla y qué acción tengo que tomar. Entonces así, una inmensa tabla. Ahora creo que lo hicieron un poco más sencillo con algún método gráfico, pero en los primeros cajeros se hacían directamente en tablas. Y era para especialistas. Había que entrar hermosas tablas, larguísimas, porque son muchos estados. Entonces, todo lo que es interfaz hombre-máquina, acá les puse el ejemplo con los cajeros, pero cualquier programa que ustedes escriban, también tiene que hacer ese tipo de cosas, también tiene que, de alguna manera, presentar una serie de pantallas y presentar una serie de, o solicitar al usuario una serie de entradas antes de poder dar un cierto resultado.

Y esa interacción hombre-máquina está pautada por esta secuencia de eventos, secuencia de acciones que el usuario tiene que hacer y que a su vez la máquina tiene que hacer, que perfectamente se puede representar a través de una máquina de estados.

## 01:46:41 – 01:51:41

Otra cosa que es muy habitual representar como máquina de estados son los protocolos de comunicación. ¿Alguien sabe lo que es el TCP? Sí, hay que saber más o menos. Es un protocolo de comunicación. Ahí arrancamos bien. Leíste el pizarrón. Perfecto. Bien. ¿Ahí? No recuerda.

Implementa IP. No. No. Pero por lo menos están empezando a aproximarse. Él sabe. Ahí el compañero dice que el compañero de uso gris sabe. ¿No? Bien. A ver, vamos a empezar por un paso previo. Si no saben esta, se complica. ¿Alguien sabe lo que es IP?

¿Qué es IP? A ver. No, no, ya veo que no. Venimos mal. ¿Dirección de internet? No, no es. Eso es la dirección IP. Yo pregunté IP, ¿qué es? Exacto. IP significa Internet Protocol. Y es el protocolo de comunicación que se usa en la red internet.

El TCP es parte de la familia de protocolos IP, en realidad. Porque IP es un protocolo, es uno de los protocolos, como es el más, digamos, el que se usa siempre, por decirlo de manera, es el que da nombre a toda familia. Pero en realidad, por ejemplo, ¿nunca escucharon hablar del TCP IP? Bueno, TCP IP es porque también La pareja habitual del IP, una pareja estable, es el TCP. El TCP quiere decir Transport Control Protocol, TCP. Es un protocolo de comunicación que permite establecer sesiones sobre Internet. Cuando yo me conecto a una página web, para poder recibir la página web y que se muestre en mi browser el contenido de la página, El browser, cuando yo escribo la URL esa, el http:// establece una sesión TCP y esa sesión TCP, el protocolo me asegura que los paquetes que viajan a través de esa sesión llegan a destino.

Y si no llegan, el TCP se encarga de retransmitirlos. O sea, es un protocolo que asegura la transmisión. Ese protocolo, al igual que todos los protocolos de la familia TCPIP, la familia IP, se especifican a través de algo que en su momento lo comentamos hace unas clases cuando hablamos del código ASCII. Se especifican a través de las llamadas RFC. Lo hace una organización que es la que desarrolla los RFCs. Y RFC significa Request for Comments, que en realidad Internet nació así, nació como aportes de la comunidad científica, de la comunidad universitaria al desarrollo del protocolo. Con lo cual quedó ese nombre porque dan solicitudes de comentarios.

Los RFC, los comenté, están escritos en ASCII, 7 bits. Son horribles de leer, no tienen formato, no tienen nada tan... Formato sí, pero no tienen ninguna cosa divertida como subrayado, ese tipo negrita, nada, nada. Texto plano, puro y duro. Si ustedes van al RFC que especifica el protocolo TCP, van a encontrar que está especificado como una máquina de estados. ¿Cómo hicieron para dibujar una máquina de estados con este... Con características ASCII es otro problema, pero eso es una máquina de estado definitiva. Porque justamente, típicamente para iniciar una sesión, o sea, para hacer una sesión de comunicación, yo tengo que iniciarla.

Primero tengo que hacer un pedido de iniciación.

## 01:51:42 – 01:56:41

El servidor me tiene que contestar aceptando el pedido de iniciación de la sesión. Una vez que logré estar en estado, digamos que me aceptaron en la sesión, voy a pasar en estado de transferencia. Voy a poder mandar y recibir información en esa sesión. ¿No? Ahora, yo voy a estar en estados parciales. Yo mandé algo y estoy esperando la confirmación. Entonces, voy a estar esperando una confirmación del otro lado. Si la confirmación no llega, en el tiempo que yo esperé, o que está establecido como timeout, como tiempo máximo de espera, voy a tener que pasar a un estado de retransmisión.

Y si en realidad pude recibir la respuesta, tengo que ahora pasar al estado de confirmarle al otro extremo de que recibí la respuesta. Y bueno, todo eso, en definitiva, se especifica a través de una máquina de estados. Porque los protocolos de comunicación típicamente requieren para ser especificados, modelar todas esas situaciones en las cuales me puedo encontrar y qué tengo que hacer o esperar en los distintos estados de la comunicación. Y por eso es tan apto el mecanismo de la máquina de estados para hacer ese tipo de modelados. Cuando hago ese tipo de máquinas de estados, que incluso nosotros las vamos a utilizar para modelar algún tipo de programa que vamos a hacer, los programas después vamos a ver que trabajamos con interrupciones y con modelado de máquinas, de controladores hechos por software, vamos a usar máquinas de estado.

Pero capaz que vamos a usar máquinas de estado, quizás en algunas situaciones un poco laxas, no tan formales de decir OK, la máquina de estados es un diagrama en el cual tengo un estado y la transición de contemplar la entrada y a considerar todos los casos posibles de entrada, sino que voy a hacer un modelado donde, por ejemplo, de este estado a este estado, voy a ir cuando el tiempo sea mayor que 100 milisegundos. Y acá la salida va a ser, no sé, cero. Eso en realidad, si yo he modelado en el sentido absolutamente purista, Debería definir cuál es la granularidad de mi variable tiempo.

Y si mi variable de tiempo, por ejemplo, cuenta de un milisegundo, tendría que hacer 100 estados, ¿no? Del 0 al 1, del 1 al 2, del 2 al 3 y así hasta llegar al 100. Y eso lo estoy compactando en una máquina de estados donde voy a decir simplemente si el tiempo es mayor que 100 milisegundos, sabiendo que el tiempo es un contador. Porque en realidad no me importa, yo no voy a construir un circuito que haga esto. Yo voy a construir un programa que haga esto. Entonces me interesa un modelo de abstracción superior al que usamos cuando tenemos que construir un circuito. Porque el circuito, si tengo que llevar un contador para contar el tiempo, tengo que tenerlo.

Y si voy a hacerlo puristamente, tendría que hacerlo con tantos estados como número de cuenta tengo que hacer. Pero nuevamente, yo podría también diseñar circuitos no usando la metodología del curso que implica una máquina de estados pura y dura, sino usando la técnica famosa de divide y conquista das. Que es, OK, bueno, puedo modelar haciendo esto y construye un contador que cuente hasta 100. Y la salida de ese contador que cuente hasta 100 lo uso como entrada de otra máquina de estados que yo hago. distinta, que va a ser la que maneje la máquina, digamos, lo que haga el control de lo que estoy controlando.

Por ejemplo, ahí estoy controlando un semáforo, cualquier cosa, una lavarropa. Y entonces la voy a construir con distintos circuitos, en vez de pensarlo como una inmensa máquina de estados infernal, divido esa máquina de estados en subpartes, digamos la metodología de divide y conquistarás, Y esas partes las hago en forma individual. Si quizás muchas de ellas con máquina de estados, otras puedo emplear otro tipo de técnicas.

## 01:56:42 – 02:01:40

Porque en definitiva el objetivo es lograr tener el circuito final. ¿Ok? Entonces... Cuando estoy trabajando en programas o cuando estoy trabajando en circuitos por la metodología de divide y conquistarás, yo puedo usar diagrama de estado de mayor nivel de abstracción. Donde aparezcan cosas como condiciones complejas, por ejemplo. Paso de aquí a otro cuando A and not B. A es una cierta condición, B es otra condición y entonces yo quiero pasar al otro estado cuando se dé esta condición y no se dé esta.

¿Se entiende? O sea, son nuevamente diagramas de estado modelados por máquina de estado con un nivel de abstracción superior que me permite ver gráficamente en un solo vistazo cómo se comporta la máquina completa. Y después, bueno, si yo tengo que implementar el circuito, voy a tener que implementar cada parte por separado para poder tener una máquina de estados y entradas generadas por otras máquinas de estado o por otros circuitos para poder lograr lo que yo quiero.

Y cuando voy a hacer esto usado para la programación, en realidad Lo que tiene de bueno emplear el modelado de máquina de estados para hacer programas, por supuesto, el programa tiene que tener sentido hacerlo en máquina de estados, porque si no, no se puede forzar las cosas tampoco para hacer todo. Pero hay muchos programas, o por lo menos parte de los programas, que efectivamente son muy bien modelados. Como dijimos, la interfaz es una máquina. Y modelar una máquina de estados por programa Es muy sencillo. A ver si a alguien se le ocurre cómo se hace.

Si ustedes tuvieran que escribir un programa, un procedimiento, una rutina, que sea, vamos a decir, que sea voy máquina de estados y va a recibir entrada. ¿Cómo haría? ¿Cómo haría? Un case, o sea, un switch. ¿No? ¿No?

Bueno, podrías hacer un if en else, pero típicamente, o sea, genéricamente es un switch. ¿Un switch en qué? ¿Switch en? El valor de la entrada. Ahí me pone a hacer un switch en el valor de la entrada. Bien, ¿están todos de acuerdo? Primero en el estado, dicen por ahí, el compañero se baja a su posición y dice que sí, todo de acuerdo. Bien, en realidad la respuesta es, depende. Normalmente conviene hacer un switch primero en el estado y luego en las entradas, porque es más claro.

Pero a veces conviene hacerlo al revés. Depende un poco de la relación de la cantidad de entradas distintas en función de la cantidad de estados distintos. Cuando la cantidad de estados en general es grande respecto a las entradas, conviene hacerlo como clásico. Switch en estados. Y entonces, por ejemplo, acá hago switch estado. Case, estado 1. ¿Y qué hago en el case estado 1? Supongamos que, después voy a seguir con los otros estados, con los otros valores posibles de estado.

¿Qué tengo que hacer en el case estado 1?

## 02:01:49 – 02:06:52

Hacer lo que tenga que hacer. ¿Y qué es hacer lo que tenga que hacer? O sea, el compañero dijo, hacer lo que tenga que hacer y cambiar de estado. Yo con la parte de cambiar de estado estoy de acuerdo, pero todavía no me quedó claro qué es hacer lo que tenga que hacer. A ver, tengo que verificar la entrada, porque en la máquina de estados, ¿qué hace? ¿Qué hace la máquina de estados? Está en un estado. Yo estoy en el switch en estado 1. ¿Qué tengo que fijarme en estado 1? ¿Qué tengo que fijarme en estado 1?

¿Cuál es la entrada? Y en función de entrada, cambiar de estado, como dijo el compañero, ¿y qué más? Dar la salida. ¿Y tengo que hacer algo más? En principio, no. Por lo menos en las máquinas de estado, llamémosle, simples. En las máquinas de estado abstractas, de un nivel de abstracción muy alto, sí voy a tener que hacer más cosas. Pero en la máquina de estado simple, simplemente quiero hacer en el programa lo que hago en circuito. Es tan sencillo como hacer el switch en la entrada.

Y acá pongo case entrada 1. y acá que hago? hago básicamente la salida igual lo que tenga que hacer y estado igual lo que tenga que ser y después sigo el otro case y así hasta que cierro este switch acá hago un break Y acá hago el case para el estado 2.

Y así sucesivamente. Aquí el C tiene algunas restricciones para hacer un modelado formalmente elegante o prolijo para los puristas de los modelados. En dos aspectos. Uno en la salida y el otro en el estado. Esa variable de estado que yo hago el primer switch. ¿Cómo tiene que ser? Si yo considero que máquina de estados es un procedimiento, una función. Estado. ¿Yo qué necesito de la variable estado? Perdón. Sí, sí, pero si yo invoco, o sea, este procedimiento lo que yo voy a hacer es cada vez que tengo una entrada voy a invocar el procedimiento, ¿no?

Porque lo que escribí, la firma del procedimiento es voy máquina de estado, máquina de estado, ¿sí? Entradas. Entonces, cada vez que yo tengo una entrada, cada vez que el clock me dice, tenés una entrada nueva, o sea, invocar el procedimiento es equivalente a hacer el clock, ¿no? El flanco del reloj. Tengo que evaluar la entrada. Lo invoco con la entrada. ¿Qué pasa con el estado? Yo puedo poner acá, no sé, estado. Bien, para el estado hay dos soluciones en C. Uno es que sea una variable global.

¿Por qué tiene que ser una variable global? Porque si yo defino así esa variable como local, ¿qué sucede en C? Cada vez que entras se reinicia, o sea, se inicializa. Si yo no la inicialicé en particular, no sé con qué valor entra. Entonces, estas variables son locales. La variable que yo defino dentro del procedimiento es la variable local. La variable local tiene alcance de instancia.

## 02:06:54 – 02:11:03

O sea, yo la invoqué, invoqué la ejecución de la función, de la rutina, digamos, del procedimiento. Y cuando salgo, la variable se destruye. Pero el estado no se puede destruir, porque justamente el estado es el estado de la máquina. Con lo cual tendría que ser global. En sí hay otra solución. que es lo que se llama static. El atributo static a una variable local la convierte en global. En realidad, a ver, desde el punto de vista de la visibilidad, el alcance de la variable sigue siendo el procedimiento, pero se comporta como una variable global en términos de su vida.

Vive más allá de la instancia. O sea, se conserva de una instancia a otra. Para la salida, dependiendo de cuál sea la salida, normalmente lo que vamos a tener que hacer es o poner la salida como una variable global o pasarla por referencia en la llamada. Entonces, el modelo de mi máquina de estados Como una caja negra que le entra una entrada y le sale una salida y el estado está acá. Que sería, yo invoco a esto y el resultado de la invocación me devuelve la salida. Es solamente posible para algún tipo de datos de salida, no para todos. Porque, por ejemplo, las funciones en C no pueden devolver estructuras, ese tipo de limitaciones que tiene C como lenguaje de programación.

Para hacer, digamos, una aproximación, tengo que usar variables globales o variables estáticas para manejar el estado y tengo que usar pasajes por referencia o variables globales para dar la salida. Pero salvo esos detalles, que son detalles más bien de adaptación al lenguaje C en particular, hacer una máquina de estados, hacer un programa que uno lo pensó como una máquina de estados, es trivial. O sea, no hay forma de equivocarse. O sea, si ustedes se pusieran a hacer el programa de un cargador automático sin hacer una máquina de estados, se volverían locos.

terminarían en 4 o 5 veces el tiempo que les lleva a hacerla con un modelo de banking en estados. Y además con una tasa de posibilidad de error muchísimo mayor. Acá es un switch en el estado, switch en la entrada. Listo. No hay forma de equivocarse. O sea, y con este estado, esta entrada, ¿qué hago? Voy a tal estado, hago tal cosa. Display tal cosa. Estado siguiente, tal cosa. Ya está.

No tengo, en la parte de programa, cuando estoy haciendo el código, no tengo ni que pensar. Pensé todo en otro lugar. Pensé en un diagrama gráfico que es mucho más fácil de para imaginarse las cosas, para ver los bucles, para ver que todo esté en orden. Con lo cual, esto es una herramienta muy poderosa de diseño de programas. No se olviden de esto, porque si bien lo damos aquí en arquitectura con el objetivo de usar este tipo de modelado con el fin de diseñar circuitos secuenciales, también es una muy buena herramienta para programar. ¿Alguna pregunta? Nos vemos el viernes.
