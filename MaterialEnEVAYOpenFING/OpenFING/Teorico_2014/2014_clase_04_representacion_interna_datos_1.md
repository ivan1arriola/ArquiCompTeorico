---
id: "T02_2014_clase_04_representacion_interna_datos_1"
curso: "Arquitectura de Computadoras"
categoria: "por_tema"
tema_codigo: "T02"
tema: "Representación de datos y codificación"
tipo: "teorico_2014"
anio: 2014
numero: 4
titulo: "Clase 2014 #04: Representación interna de datos I"
duracion: "02:05:53"
fragmentos: 25
subtitulos: 1753
palabras: 11978
fuente_vtt: "OpenFING/Teorico_2014/vtt_originales/2014_clase_04_representacion_interna_datos_1.vtt"
archivo_jsonl: "OpenFING/Teorico_2014/2014_clase_04_representacion_interna_datos_1_fragmentos.jsonl"
---

# Clase 2014 #04: Representación interna de datos I (2014)

- **Tema:** T02 — Representación de datos y codificación
- **Tipo:** Clase teórica (2014) | **Año:** 2014 | **Duración:** `02:05:53` | **Fragmentos:** 25 | **Palabras:** 11978
- **VTT original:** `OpenFING/Teorico_2014/vtt_originales/2014_clase_04_representacion_interna_datos_1.vtt` | **JSONL RAG:** `OpenFING/Teorico_2014/2014_clase_04_representacion_interna_datos_1_fragmentos.jsonl`

> **Nota para agentes de IA:** Transcripción automática depurada en párrafos sin invención ni corrección académica del texto hablado. Contrastar términos técnicos contra `02_Apuntes_Teoricos/` y citar `id` + marca temporal.

## Índice de bloques (5 min)

| Bloque | Rango | Palabras | Inicio texto |
|---:|---|---:|---|
| `p001` | `00:00:00 – 00:04:59` | 571 | una forma así, que es una pareja formada por el largo de la cantidad de car... |
| `p002` | `00:05:02 – 00:10:07` | 554 | y signo? 2 a la n menos 1 menos 1 es el valor más grande que puede represen... |
| `p003` | `00:10:07 – 00:15:07` | 374 | Y por cada bit del código, reemplazo 0 por 1 y 1 por 0. Y lo que da es el c... |
| `p004` | `00:15:13 – 00:20:07` | 407 | Esto da 0, 0, 1, complemento a 1, más 1. Esto da 1 más 1 me da 0, me llevo ... |
| `p005` | `00:20:19 – 00:25:17` | 489 | Se las digo. La regla consiste en recorrer el número original de derecha a ... |
| `p006` | `00:25:28 – 00:30:29` | 550 | Y menos 3 no lo tengo hecho, pero sería 0, 1, 1 complemento a 2. Daría 1, 0... |
| `p007` | `00:30:30 – 00:35:35` | 359 | ¿Cuál es el positivo más grande que puedo representar? ¿Sí? 2 a la n menos ... |
| `p008` | `00:35:35 – 00:40:37` | 457 | 1 me da 1. Esto da 1, 1, 0. 1, 1, 0 es la representación de... Menos 2. ¿Qu... |
| `p009` | `00:40:37 – 00:45:37` | 503 | positivos naturales usando en vez de los números sus representaciones en co... |
| `p010` | `00:45:38 – 00:50:41` | 489 | 0, 0, 0, 1, 1, 1, 0, 0, 0. Esto da 0, esto da 1, esto da 1, esto da 1, esto... |
| `p011` | `00:50:41 – 00:55:42` | 523 | Te puede pasar eso con la multiplicación. Ahora bien, acabamos de decir que... |
| `p012` | `00:55:42 – 01:00:41` | 457 | quede con el módulo 2 a la n. Si yo no hago el último módulo, como sería es... |
| `p013` | `01:00:45 – 01:05:45` | 536 | ¿Qué pasa con el ocho? El ocho no puedo representarlo en tres bits sin sign... |
| `p014` | `01:05:45 – 01:10:44` | 410 | Si el carry está en 0, el resultado es correcto. Si el carry está en 1, el ... |
| `p015` | `01:10:47 – 01:15:48` | 628 | qué le interesa considerar. Si está usando representación binaria, le va a ... |
| `p016` | `01:15:48 – 01:21:05` | 508 | Uno lo mira y dice, ah, no, está bien, eso sí, uno, listo. Sumo, tato, barr... |
| `p017` | `01:21:05 – 01:26:03` | 498 | Eso me acuerdo porque había un cuento de ciencia ficción, un cuento corto, ... |
| `p018` | `01:26:10 – 01:31:07` | 483 | ¿Perdón? El último es el... Todos ellos. El carácter null. Porque dije, voy... |
| `p019` | `01:31:10 – 01:36:10` | 476 | Es el código binario del 3, que es 00110011. Cuando llego acá, ¿qué tengo? ... |
| `p020` | `01:36:13 – 01:41:12` | 532 | AND 1 es 0, 1 AND 0 es 0 y 1 AND 1 es 1. Por lo tanto, si yo a esto le hago... |
| `p021` | `01:41:14 – 01:46:18` | 557 | le hago el OR. Bit a bit con el código binario que es 0, 0, 1, 1, 0, 0, 0, ... |
| `p022` | `01:46:18 – 01:51:16` | 433 | Sí. Se hacen así. Así no. A ver, la multiplicación se hace con el algoritmo... |
| `p023` | `01:51:20 – 01:56:20` | 347 | se los termina con 4 bits de una codificación especial que indica simultáne... |
| `p024` | `01:56:23 – 02:01:24` | 397 | Si vos sumás directo, o sea, sumás directo, por ejemplo... No sé. 0, 0, 0, ... |
| `p025` | `02:01:25 – 02:05:53` | 440 | un lugar a la derecha. Entonces, para correr cuatro lugares a la derecha, ¿... |

---
## 00:00:00 – 00:04:59

una forma así, que es una pareja formada por el largo de la cantidad de caracteres y la cadena de caracteres y otro sistema de codificación que básicamente lo que hace es reservar un carácter especial, que es el carácter null, para colocarlo al final de la cadena para indicar que terminó. Bien. ¿Cuántos bytes ocupa en la memoria de una máquina un string de 25 caracteres? En el segundo. El segundo es el que acabo de decir que era el AQZ. ¿Por qué 25 por 8? 26 bytes, efectivamente. ¿Por qué?

¿Se acuerdan que un carácter, ya sea en ASCII o en MPC, no estamos considerando, o en ISO 8859, no estamos considerando los juegos de caracteres asiáticos o, digamos, de Jano Oriente, que tienen 16 bits? Estamos hablando de todos los que son representados en 8 bits. Cada carácter se guarda en un byte. Por lo tanto... si yo tengo un texto, un string, una cadena de 25 caracteres, ocupa 25 bytes la cadena, pero necesitamos un byte adicional, ¿para qué? Para guardar el carácter null, que es el marca de fin. Es una cosa importante cuando ustedes quieran reservar memoria para guardar textos. En algunos casos, si están trabajando a bajo nivel, van a tener que tener cuidado de guardar el lugar que ocupa el carácter nul, por más que no se muestra.

El carácter nul no se ve, pero está como parte de la codificación. Bien. Después que vimos la vez pasada, empezamos a trabajar con los números. ¿Cómo representamos números? El primer tipo que vimos, ¿cuál era? El natural. El natural son los enteros insignos, o sea, son los positivos y el cero. ¿Cuál dijimos que es el... Código binario natural, ¿cuál es la representación natural para representar números naturales? La expresión en base 2 que se llama representación binaria, que en definitiva es su expresión en base 2.

¿Cuál es la diferencia sustancial, sustantiva, entre la representación binaria y la expresión en base 2 de un número? El largo. La expresión en base a dos números está formada por un conjunto, en principio no acotado, infinito, de dígitos. Potencialmente infinito, o sea, depende del número. Eventualmente puede ser infinito. Pero lo que es importante es no acotado. Una representación tiene un número acotado de bits, de dígitos binarios. Y en función de eso, ¿qué aparece como propiedad de la representación? El rango, parece un rango que es los números que puede representar. Si tenemos n bits, ¿cuál es el rango de la representación binaria?

¿Cuál es el más chico y el más grande? Entre 0 y 2 a la n menos 1 abajo, ¿no? 2 a la n menos 1. Perfecto. Muy bien. Después pasamos, digamos, seguimos con los números, pero pasamos a ver números de qué tipo. Números enteros, o sea, que ya tenían signo. Y ahí vimos tres representaciones la vez pasada. ¿Cuál fue la primera? ¿Bien?

Valor y signo fue la primera. Valor y signo. ¿Cómo se construye la representación valor y signo si yo tengo n bits para representarlo? Ahí va. Dejo, no, separo un bit o reservo un bit o tomo un bit, normalmente el más significativo, para establecer el signo. Si es 0 es positivo, si es 1 es negativo, también es por convención. Y los n-1 bi-restantes, los menos significativos, representan el valor absoluto del número expresado en base 2. Bien, ¿cuál es el rango de representación, valor

## 00:05:02 – 00:10:07

y signo? 2 a la n menos 1 menos 1 es el valor más grande que puede representar y el menos eso es el valor más negativo que puede representar. Bien, también vimos que tenía propiedades, otras propiedades que nos interesaban, analizar cuáles eran. La cantidad de representaciones de 0 y qué más. El orden, si conserva el orden, o sea, si yo comparo los códigos binarios, es lo mismo que comparar Los representados, los números representados. Y la última propiedad que nos interesaba, ¿cuál es? ¿Qué? Si conservas operaciones.

Quiere decir, la pregunta es, si yo opero con las representaciones, el resultado que obtengo es la representación del resultado de la operación entre los números. Y eso es muy importante. ¿Por qué? Porque el hardware de las computadoras solamente va a implementar una aritmética. ¿No? Y entonces es importante saber si yo opero con esa aritmética sobre la representación, ¿qué efecto tengo? Bien, la valor y signo. Veamos. ¿Cuántas representaciones del ensayo tengo? Dos.

¿Conserva el orden? No. ¿Por qué? digamos rápidamente. Los negativos son posteriores a los positivos. ¿Y conserva las operaciones? Tampoco. O sea, digamos, no conserva el orden, tiene dos ceros y no conserva las operaciones. Es una representación, digamos, que tiene pocas cualidades, pero es simple, ¿no? Porque es simplemente fácil de armar.

Me quedo con el signo y listo. Bien, después vimos otra representación. ¿Cuál? ¿Cuál es la siguiente? O alguna de las siguientes. Desplazamiento, efectivamente. La siguiente que vimos fue desplazamiento. La representación desplazamiento, ¿qué es lo que hace? ¿Cómo representa un cierto número n? Le suma un cierto número que está establecido, que es una convención para esa representación, de n. y expresa en base 2 n más d.

Esa suma la expresa en base 2 y ese es el código binario. Por supuesto que d es una propiedad de la representación y si bien potencialmente podríamos usar cualquier d, hay dos d que son los habituales. ¿Cuáles? 2 a la n menos 1 arriba y 2 a la n menos 1 menos 1. Son las dos variantes de D que se usan habitualmente. Repasemos las propiedades de la representación desplazamiento. ¿Cuántas representaciones del CEO tiene? Una sola. ¿Conserva el orden?

Sí, conserva el orden. Si yo comparo las representaciones, equivale a comparar a los números representados. ¿Conserva las operaciones? No. Vimos el otro día que eso es fácil o relativamente sencillo de ver, que si yo tengo sumar N1 y N2, estoy sumando N1 más D más N2 más D, eso da N1 más N2 más 2D. Claramente el resultado no es la representación de N1 más N2, porque en todo caso, si es representable, la representación es N1 más N2 más D, no 2D. ¿De acuerdo? Bien, finalmente vimos la cual. ¿Cuál fue la última que vimos?

Complemento a 1. La complemento a 1 representaba un cierto número. ¿De qué manera? Había dos casos. Si era positivo o cero, lo representaba por su expresión en base 2. y sea negativo por la expresión en base 2 de su valor absoluto, y a eso se le hacía la operación de complemento a 1. ¿Cuál es la operación de complemento a 1?

¿Cómo se hace una operación de complemento a 1? La operación complemento a 1, como dice la compañera, es una operación bit a bit.

## 00:10:07 – 00:15:07

Y por cada bit del código, reemplazo 0 por 1 y 1 por 0. Y lo que da es el complemento a 1 del original. Bien. ¿Cuántas representaciones del SEO tiene el complemento a 1? Dos, ¿conserva el orden? No. ¿Conserva las operaciones? No, tampoco. Dijimos, tampoco es una representación muy interesante porque no tiene propiedades interesantes. Sin embargo, es importante mencionarla porque permite introducir la representación de enteros posiblemente más importante o más relevante a nivel de números acotados de bits, o sea, de palabras de n bits.

Seguimos en el capítulo tipo entero. Y ahora vamos a ver la representación complemento a 2. En la representación complemento a 2, un cierto número n es representado de la siguiente manera. Si el número n es mayor o igual que 0, le corresponde la expresión de n en base 2. Y si n es negativo, le corresponde la expresión en base 2 de su valor absoluto, al cual se le hace la operación complemento a 2.

La operación complemento a 2 la represento mediante dos rayas horizontales. El complemento a 2 de un cierto valor se define como el complemento a 1 más 1. Módulo 2 a la n. Esto es módulo. Siendo n la cantidad de bits... que uso en la representación o en el X. Vamos a ver, por ejemplo, ¿cuál es el complemento A2 de 0, 0, 1? Si yo le hago el techo, techo. O si quieren, vamos a escribirlo acá.

El techo, techo de 0, 0, 1. ¿Cuánto es? ¿Qué es lo que tengo que hacer? ¿Qué es lo que tengo que hacer? Tengo que hacer el complemento a 1 y sumarle 1, ¿verdad? O sea, primero hago el complemento a 1. ¿Cuál es el complemento a 1 de 0, 0, 1? Es 1, 1, 0. Más 1 me da 1, 1, 1. Otro ejemplo. Vamos a ver el complemento a 1 de 0, 1, 0.

El complemento a 2, perdón. De 0, 1, 0. ¿Cuánto es? Es 1, 0, 1, más 1, que me da 1 más 1, me da 0, me llevo 1, 1 más 0 me da 1, no me llevo nada, 1. Vamos a ver cuánto es el complemento a 2 de 1, 1, 0.

## 00:15:13 – 00:20:07

Esto da 0, 0, 1, complemento a 1, más 1. Esto da 1 más 1 me da 0, me llevo 1, 1 más 0 me da 1, no me llevo nada, 0. Bien, hagamos, por ejemplo... Un detalle. En realidad esta no se precisa. No se precisa. Es más una. O sea, está de más. Porque siempre da menor que eso. A ver, veamos, por ejemplo... El 1, 1, 1 complemento a 2.

Esto es complemento a 1, que da 0, 0, 0, más 1, esto da 1, 0, 0. ¿Perdón? ¿Perdón? La primera observación, se puede seguir haciendo ejemplos si van a comprobarlo. La primera observación que esta operación de qué tipo es. Es una operación que aplicada dos veces, ¿qué da? Da identidad. O sea, si yo aplico complemento a dos al complemento a dos de algo, obtengo ese algo. Ejemplo. Hice 0, 0, 1, complementa 2, me dio 1, 1, 1, y el complementa 2 de 1, 1, 1, me dio 0, 0, 1.

Bien, esta es la regla de definición, la regla formal. Capaz que podemos ver un ejemplo de más bits para pensar la otra regla que vamos a ver. Vamos a ver, sí. Todos ceros. Bien, vamos a otro ejemplo. Todos ceros. Complemento. Esto da... Da 1, 1, 1, más 1. Esto da...

0, me llevo 1. 0, me llevo 1. 0, me llevo 1. Acá sí, este es el único caso en que vale el módulo 2 a la n, efectivamente. ¿Qué? No estoy hablando de representaciones. Estoy haciendo el complemento. Complemento a 2 para practicar cómo es. Para darnos cuenta cómo se... cómo se hace un complemento a 2. Después vamos a estudiar la representación, en realidad.

Bien. Vamos a un ejemplo de 4 bits. Vamos a ver el 1010, por ejemplo. Vamos a hacer el complemento a 2 de esto. Primero tengo que hacer el complemento a 1, que me da 0101. más 1, me da 0, me llevo 1, 1, 1, 0. Vamos a hacer otro ejemplo de 4 bits. Vamos a hacer el ejemplo 0, 1, 0, 1, complemento a 2, me da el 1, 0, 1, 0, más 1, me da 1, 1, 0, 1. ¿De acuerdo? Bien.

La regla mnemotécnica que se puede emplear para hacer esto más rápido y no estar haciendo el complemento a uno y sumarle uno, es la siguiente. A ver, capaz se les ocurra a ustedes. Mirando esos números...

## 00:20:19 – 00:25:17

Se las digo. La regla consiste en recorrer el número original de derecha a izquierda. E ir copiando los bits. hasta que se encuentre el primer 1 inclusive. O sea, copiar hasta el primer 1 inclusive. Y a partir de allí se cambia 1 por ceros y 0 por unos. Repito la regla mnemotécnica. Se recorre de derecha a izquierda el número original y se van copiando los bits hasta el primer 1 inclusive. Y a partir de allí se permutan ceros por unos. Es decir, un cero pasa a ser uno, uno pasa a ser un cero. Apliquemos la regla a este.

Al 0, 0, 1. De derecha a izquierda hasta el primer uno. ¿Cuál es el bit menos significativo del complemento 2? Bueno, copio este 1. A partir de ahí, ¿qué hago? Cambio ceros por unos. Uno, uno. Veamos este. Uno, cero, uno, cero. ¿Qué tengo que hacer? Tengo que recobrar de derecha a izquierda copiando los bits hasta el primer uno inclusive.

Copio el cero porque no es uno. Copio el uno. Llegué al primer uno, también lo copio. Y luego cambio, este me queda en 1 y este me queda en 0. 0, 1, 1, 0. Efectivamente ese es el número. Apliquémoslo a esto. De derecha a izquierda copio hasta el primer 1. ¿Cuál es? Bueno, es 1 solo porque es el primer 1 ya de entrada. A partir de ahí cambio 0 por 1.

Efectivamente es 1, 0, 1, 1. El 0, que querían hoy, copio hasta el primer 1. No hay primer 1, así que copio todos esos. ¿Se entendió la regla de la mnemotécnica? Para hacerlo más rápido. Esa regla, por supuesto, es consecuencia del complemento más 1, ¿no? Por la forma en que arrastra el 1S, cómo afecta. Si se ponen a pensar, si yo tengo un 1, va a ser el último afectado por el arrastre de las sumas. Y a partir de ahí tengo que cambiar. Bueno, ahora sí vamos a la representación. Vamos a analizar para... 3 bits para ver el ejemplo y después generalizamos.

Vamos a ver qué representaría el 000, el 001, el 010, el 011, el 100, el 101, el 110 y el 111. Nosotros dijimos... Si es mayor o igual que 0, es la expresión en base 2. Y si es negativo, es el complemento a 2 de la expresión en base 2 del módulo. ¿Cuál sería, por ejemplo, la representación del menos 1? Siguiendo esta regla. Es el complemento a 2 de 0, 0, 1. El complemento a 2 de 0, 0, 1 es 1, 1, 1. Con lo cual quiere decir que esto representa al menos 1 de acuerdo a la regla de representación.

¿Cuál sería la representación del menos 2? El módulo es 2, 0, 1, 0, complemento a 2 es 1, 1, 0. 1, 1, 0 es este. Este representa al menos 2. ¿Cuál sería la representación del menos 3?

## 00:25:28 – 00:30:29

Y menos 3 no lo tengo hecho, pero sería 0, 1, 1 complemento a 2. Daría 1, 0, 1. 1, 0, 1. Esta de acá es la representación del menos 3. Bueno, parece razonable que esta sea la representación del 0, ¿no? Que esta sea la representación del 1, que esta sea la representación del 2, que esta sea la representación del 3. Y hasta ahí el sistema es consistente, ¿no? Los positivos se expresan en base 2, los negativos se expresan por el complemento a 2 de la expresión en base 2 del valor absoluto. ¿Qué pasa con el 1, 0, 0? ¿Cuál es el complemento a 2 del 1, 0, 0?

Es el mismo. Es 1, 0, 0. ¿No? Por aplicar una regla, el 0 es el mismo, el 0 es el mismo, el primero que es el 1, lo copio y no tenemos nada para cambiar. ¿Qué? No. Solamente los que tienen el primer 1 y todos 0. Sí, efectivamente. Te faltó precisión en la afirmación. Bien. ¿Y qué hago?

El 1, 0, 0. Por un lado es el 4. Pero también podría ser el menos 4. Porque como el 1, 0, 0 es igual a su complemento a 2, podría entrar en la primera categoría o podría entrar en la segunda. Depende del caso. ¿Están todos de acuerdo? El compañero hizo una afirmación, dice, depende del caso. Les pregunto, ¿están de acuerdo con esa afirmación? Bien, tenemos que definirlo por una convención, efectivamente. ¿Por qué?

Porque no puede depender del caso, porque el problema es que la representación, recordemos, tiene que ser unívoca, en el sentido, o bien unívoca, a cada objeto tiene que corresponder un código binario y viceversa, el mismo. O sea, no podemos estar cambiando... ¿Qué? Está bien, pero por convención tenés que decidirte antes, no en función del caso. Porque si no, digamos, tendría que ponerme de acuerdo contigo. Bueno, ¿vos qué complemento a 2 usaste? ¿El que el 4 es el positivo o el negativo? Entonces eso no es un estándar, ¿no? Ahora, si ustedes tienen que elegir si eso es el 4 o el menos 4, ¿qué elegirían?

El 4, no, el menos 4. El menos 4. ¿Todos de acuerdo? Sí, ¿por qué? ¿Sí? Porque básicamente que sea el menos 4 es consistente con el hecho que los restantes números negativos tienen su bit más significativo en 1. O sea, si yo asumo que es el menos 4, se parece a los demás negativos, su representación. Su representación es consistente con los negativos. Si yo asumiera que es el 4, tengo un problema. Sería el único positivo cuyo bit más significativo es 1 en vez de 0.

Y de hecho, a mí me interesa que el bit más significativo esté asociado al signo, porque es una forma sencilla de saber el signo del número representado. Si no, tendría que comparar todos los bits. En cambio, si yo hago esto, fijándome en el bit más significativo, ya sé si el número es positivo o negativo en la representación complemento a 2. ¿Estamos de acuerdo? ¿Alguna duda? ¿Sí? Bien. Veamos las propiedades. Rango. ¿Cuál es el rango de esta representación?

Ahora generalicemos a partir de este ejemplo, generalicemos para N bits. n va a ser menor o igual y mayor o igual.

## 00:30:30 – 00:35:35

¿Cuál es el positivo más grande que puedo representar? ¿Sí? 2 a la n menos 1, menos 1. Ese es el mayor positivo. ¿Cuál es el número más negativo que puedo representar? es menos 2 a la n menos 1. Esto entonces es el rango. Veamos las otras propiedades que estábamos estudiando. Representaciones del 0, 1. ¿Conserva el orden? No.

¿Por qué? Por lo mismo de siempre, porque los negativos tienen códigos que son posteriores, son más grandes que los positivos, con lo cual eso es incoherente. No conserva el orden. ¿Conserva operaciones? No. Bueno, vamos a probar. Empecemos a probar. A ver. La más obvia, ¿no? Vamos a hacerlo con esos números. 1 más 2.

¿No? Esto es 0, 0, 1. 0, 1, 0. Y da C, 1, 1, 0, 1, 1. que efectivamente representa el 3. ¿Qué? ¿Dos positivos que tengan uno adelante? No, en todo caso negativos. Vamos a sumar dos negativos. Vamos a sumar, por ejemplo... Menos 1 más menos 2.

Esto es... Menos 1 es 1, 1, 1. Menos 2 es 1, 1, 0. Y esto... 1 más 0 me da 1. 1 más 1 me da 0. Me llevo 1. 1 más 1 más 1 me da 1. Y me llevo 1. Si me quedo con esto, porque siempre la representación se queda con los n bits, en este caso 3. 1, 0, 1. 1 sobre 1 es la representación de menos 3.

¿Qué? A ver. Sí, está bien. Lo que pasa es que ahí estás. A ver. Recordemos que la pregunta conserva las operaciones está partiendo de un supuesto. ¿Cuál es ese supuesto? El supuesto es que el resultado de la operación es representable. Si no, es imposible reclamarle a la representación que conserva la operación si el resultado no es representable. Acá hicimos ejemplos de resultados representables.

Vamos a ver otro caso. Por ejemplo, vamos a combinar positivos y negativos para complicarlo un poco. Vamos a hacer 2 más menos 4. Esto es 0, 1, 0. Y esto es 1, 0, 0. ¿No? ¿No? Entonces esto me da 0 más... 0 da 0, 1 más 0 me da 1, 0 más

## 00:35:35 – 00:40:37

1 me da 1. Esto da 1, 1, 0. 1, 1, 0 es la representación de... Menos 2. ¿Qué tendría que haber dado esto? Menos 2. Como el resultado era representable, entonces... Todo funcionó bien. Vamos a ver otro ejemplo. Vamos a hacer, por ejemplo, 3 más menos 2. 3 es 0, 1, 1. Menos 2 es 1, 1, 0.

1 más 0 me da 1, 1 más 1 me da 0, me llevo 1, 1 más 0 más 1 me da 0, me llevo 1. Esto da 1 acá, pero yo me quedo siempre con los 3 bits. Da 0, 0, 1, que casualmente es la representación de 3 más menos 2. El resultado de esa suma. Vamos a hacer otros ejemplos. ¿Qué pasa si yo hago 2 más 3? 0, 1, 0. 0, 1, 1. Da 0 más 1 me da 1. 1 más 1 me da 0, me llevo 1. 1 más 0 más 0 me da 1, no me llevo nada.

1, 0, 1. Esto no es la representación del 5. ¿Por qué? Porque 1, 0, 1 en complemento a 2 en 3 bits es la representación de quién? Del menos 3. Ahora bien, ¿este resultado era esperable que me diera bien? No. ¿Por qué? ¿Por qué? Porque el 5 está fuera de rango. El 5 positivo, que es el resultado de esa suma, no es representable.

¿Se entendió? Otro ejemplo. Vamos a hacer menos 4 más menos 2. Esto es 1, 0, 0. Esto es 1, 1, 0. Da 0. Da 1. 1 más 1 da 0. Me llevo 1. Esto sería 1. Me quedo con esto.

Esto... No es la representación del menos 6, 0, 1, 0. No es la representación del menos 6, ¿por qué? Y porque está fuera de rango también. O sea, la representación admite estar menos 4. Yo no puedo pretender que operando con las representaciones represente algo que no es representable. ¿Ok? Bien. Ahora, todo parece indicar que siempre y cuando el resultado sea representable, ¿qué sucede con la suma?

¿Perdón? Se conserva. O sea, la respuesta por ahora transitoria es... La suma, sí. ¿Qué quiere decir conserva la suma? Quiere decir que si yo opero con aritmética binaria, fíjense que yo las cuentas que estoy haciendo son de la escuela, ¿no? Solo que la regla que empleo no es la aritmética decimal, sino que estoy empleando reglas de aritmética binaria. 1 más 1 me da 0, me llevo 1. 1 más 0 me da 1. 0 más 1 me da 1.

0 más 0 me da 0. Es eso. las reglas de aritmética binaria con el mismo algoritmo que aprendimos en la escuela y vemos que operando con esa aritmética binaria prevista inicialmente para números

## 00:40:37 – 00:45:37

positivos naturales usando en vez de los números sus representaciones en complementos El resultado que obtengo está bien, siempre y cuando, por supuesto, el resultado de la operación sea representable. ¿Qué pasa con la resta? Exacto. O sea, la resta es una forma de suma, es una suma algebraica. ¿Cómo harían la resta de 2 menos 3? 2 más menos 3. Entonces, si conserva la suma, y esto es complemento a 2 justamente, que acepta números negativos, conserva también la resta.

O sea, la operación es la misma. La única precaución que tengo que tener para implementar la resta es que antes tengo que hallar el complemento a 2 del número que quiero restar. Listo. Fíjense, es interesante además, repasemos porque esto capaz que no quedó del todo claro o todo evidente. ¿Cuál es el complemento a 2 de menos 3? 1, 1, 0, es 3. ¿Cuál es el complemento a 2 de menos 1? 0, 0, 1, o sea, 1. ¿No? O sea, el complemento A2 también es una operación consistente.

En el sentido que si lo aplico dos veces, me vuelve a dar el original. Con lo cual, si yo le hago el complemento A2 del negativo, me vuelve a dar el positivo que me había generado ese complemento A2. Entonces, es muy fácil hallar el opuesto de un número. Simplemente le hago el complemento A2. Listo. Nuevamente, siempre y cuando sea representable. Siempre y cuando el número que yo quiero expresar esté en el rango de la representación que es aquel que vimos ayer. ¿Qué pasa con la multiplicación? Hasta ahora está muy bonito.

Vimos la suma. ¿Qué pasa con la multiplicación? Ay, borré esto, que no quería borrarlo. Bien. Acuérdense de lo que estaba en este pizarrón. Vamos a ver, vamos a hacer... Está bravo con tres vistas en la multiplicación. Vamos a hacer... Uno... Por 2. Es 0, 0, 1, 0, 1, 0. Bien. ¿Cómo es el algoritmo de multiplicación?

¿Alguien se acuerda de esto? Todo esto por 0. Si hacemos prolijito, ¿no? Como en primero de escuela era pongo 0, 0, 0. 1 por cada uno de estos pongo 1, 0, 0. 0 por todo esto es 0, 0, 0. Hago 0, 1, 0, 0, 0. Y me quedo... con los tres bits, porque yo siempre lo hago. Siempre me tengo que quedar con los últimos tres bits porque son la característica de esta representación.

Estoy usando tres bits de representación. Simplemente porque soy bastante atorrante para escribir, nada más que por eso. No es porque funciona solamente en tres bits, funciona en cualquier cantidad de bits. Bien, ustedes dirían, pero este es fácil, ¿no? O sea, tengo el 1, el 2, 2 por 1 da 2. Todo el mundo lo sabe. Este es fácil. Vamos a hacer una más complicada. Vamos a hacer menos 1 por 2. Esto de acá representa efectivamente el 2.

Está bien. Menos 1 por 2. Menos 1 era el 1, 1, 1, 2. El 2 es el 0, 1, 0. Bien.

## 00:45:38 – 00:50:41

0, 0, 0, 1, 1, 1, 0, 0, 0. Esto da 0, esto da 1, esto da 1, esto da 1, esto da 0. Si me quedo con los últimos 3 bits, ¿esto qué es? 1, 1, 0. ¿Qué número es? Menos 2. ¿Cuánto tenía que dar? Menos 1 por 2 da menos 2. Bueno, ustedes dirán, bueno, está bien, es medio de casualidad esto, ¿no? Capaz que nos dio de casualidad. Vamos a intentar algo más complicado todavía.

Vamos a multiplicar 2 negativos. Dos negativos. Vamos a poner menos 3 por menos 1. Menos 3 era 1, 0, 1, ¿verdad? Menos 1 es 1, 1, 1. Ah, esta sí, esta la compliqué bastante porque tengo todos los signos por todos lados. Entonces, 1 por todo da 1, 0, 1. Este por todos da 1, 0, 1. Y este por todos da... 1, 0, 1.

Bárbaro. Este da 1. Este da 1. 1 más 0 más 1 da 0. Me llevo 1. 1 más 1 más 0 da 0. Me llevo 1. 1 más 1 da 0. Me llevo 1. Si me quedo con los últimos 3 bits, ¿qué dio? Dio 3. ¿Qué tendría que haber dado?

3. Sí. ¿Perdón? 2 por... En la idea les iba a hacer el chiste de multiplicar 2 por 3, pero no da. Llueve no es representable en 3 bits en complemento a 2. Bien, entonces, ¿qué piensan ustedes sobre la conservación de la multiplicación? ¿Conserva la multiplicación? Y todo indica que sí, ¿no? Le vas a dar que sí.

Perdón. Si escuchamos la pregunta del compañero, por favor. Sí. A ver, la multiplicación es una sucesión de sumas. Está bien, podrías partir de esa hipótesis. Tenés algunas cosas en el medio, ¿no? Que es, tenés la operación de módulo, te quedás con cantidad de bits. Eso podría afectarte. Pero de hecho, lo que estás afirmando es una forma de justificación similar a la que vas a encontrar en las notas. Que es observar que en definitiva...

La representación complemento a 2 utiliza la aritmética del módulo. El módulo es a la n. O sea, es igual que la aritmética de módulo. ¿Se acuerdan que la aritmética de módulos es la que establece qué hacer con los restos de división entera? ¿Y qué habla? Que el resto de división entera es la suma de los restos de división entera de cada uno de los sumandos. Y las operaciones con la aritmética de módulo conservan la suma y la multiplicación siempre y cuando se tenga precaución de hacer a su vez módulo. ¿No? Esto es eso, o lo que vos afirmás, consecuencia de la multiplicación es la suma.

Lo que hay que cuidar ahí es un detallecito que es el tema de vos vas sumando y tomando complemento. ¿No? Te puede pasar que si vos podías sumar varios, que por tomar complementos te da bien, a pesar de que la suma no es representable.

## 00:50:41 – 00:55:42

Te puede pasar eso con la multiplicación. Ahora bien, acabamos de decir que conserva la suma y acabamos de decir que conserva la multiplicación. Sin embargo, esto no es cierto. ¿Qué problema? Acabamos de demostrar que es cierto y a paso a continuación decimos que no se cumple. Acabamos de tener una demostración de que se cumple y afirmamos, sin embargo, que no se cumple. Esta aparente contradicción tiene una explicación.

¿Por qué decimos que no conserva la multiplicación? Bueno, para ser coherentes con todos los libros de esta asignatura, que cuando ustedes estudien representación complemento 2 en un libro, les va a decir, la complementa 2 conserva la suma, pero no conserva la multiplicación. Ustedes dirán, bueno, una de dos. O los libros están equivocados, o... el profesor de esta asignatura está equivocado. Una de dos. Bueno, en realidad, todos tenemos razón. ¿Por qué? ¿Por qué ocurre esta aparente contradicción? Por lo siguiente.

Las computadoras históricamente implementaron el algoritmo de la suma de manera tal que lo devuelven en el doble de la cantidad de bits de los operandos. O sea, en vez de devolverte el resultado de multiplicaciones en n bits, siendo n el número de bits de cada operando, te lo devuelven en 2n. ¿Por qué piensan ustedes que hacen eso? Claro, porque si no, rápidamente te vas de rango, ¿no? Porque multiplicar, acá no pasó. O sea, la cantidad de combinaciones posibles que podía mostrarles son muy poquitas. Porque en C me voy de rango. ¿Y qué pasa?

Cuando yo entrego el resultado en 12 N bits, ¿qué sucede? Este da bien, ¿no? Si acá le agrego un 0... 0, 0, 0, 0, 1, 0. Este da bien. Bueno, está bien. Si yo multiplico dos positivos y me da mal, sería un desastre. Pero este. Si yo pongo este 0 adicional acá para completar 6 bits. Igual que puse este que es para completar 6 bits.

0, 0, 1, 1, 1, 0. ¿Qué es 0? Y bueno, tendría que hacerle complemento a dos de esto y ver qué es. Me da cualquier cosa, ¿no? Porque me da 1, 1, 0, 0, 0, 1. No, 1, 1, 0, 0, 1, 0. Eso es un número muy grande. Eso no es, si yo lo miro en 6 bits, el resultado de esa multiplicación, tal cual dio, no es la representación del menos 2, que es lo que tiene que haber dado. Y si yo miro en 6 bits, esta de acá, me dio 1, 0, 0, 0, 1, 1, esto es 0, 1, 1, 1, 0, 1.

Tampoco es, ni por asomo, la representación del 3. ¿Por qué? Porque al haber quitado el módulo 2 a la 3, o sea, ¿qué es quedarme con los 3 bits menos significativos? Es aplicar el módulo 2 a la 3. Ustedes van a ver en las notas que hay una demostración, o una mostración si quieren, de que como la conservación está determinada por la aritmética del módulo, si yo no uso el módulo, no puedo asegurar que se cumpla. Es parte clave de la historia de que conserva multiplicación el hecho que me

## 00:55:42 – 01:00:41

quede con el módulo 2 a la n. Si yo no hago el último módulo, como sería este caso, si yo me quedo con 2 n bits del resultado, yo no puedo asegurar, y de hecho no ocurre, que la multiplicación se conserva por eso es que normalmente se dice que la representación complemento a 2 conserva la suma pero no conserva la multiplicación sin embargo recuerden que si ustedes se quedaran con los n bits menos significativos de resultado si se conservaría ¿se entendió? bien ¿Preguntas? Sí.

No. No la suma no porque la suma tenés un bit más. Entonces no tiene sentido extender la representación y perder la propiedad de conservación por un bit más. Y la multiplicación vale la pena porque te vas rápidamente de rango, por eso. ¿Preguntas? ¿Preguntas? Bien, vamos a ver otra característica interesante. Dado que la multiplicación, como dijimos, se trata en forma independiente en el hardware de las computadoras porque... al hecho de devolverlo en 2n bits me genera una situación de no conservación con complemento a 2, vamos a concentrarnos en la suma.

Y vamos a concentrarnos en el hecho, bueno, ok, yo sé que si el resultado es representable, operar con las representaciones es lo mismo que operar con sumas. los números originales ahora yo cuando voy a hacer una operación con una representación a priori no sé si el resultado es representable estaría bueno encontrar una forma de saber si cuando operé con las representaciones el resultado que estoy obteniendo es válido o no O sea, una forma de saber si en realidad el resultado de esa suma era representable y por tanto lo que me dio está bien.

Para los enteros sin signo, o sea, para la representación binaria, si yo tengo representación binaria... ¿Qué forma tengo de darme cuenta si el resultado es correcto? Nuevamente, si el resultado que me dio de operar con las representaciones representa al resultado de la suma. Estoy hablando de representación binaria, números naturales, la que vimos la vez pasada. Sí, más bien precisamente el carry out. ¿Qué es esto? Si yo tengo una representación de 3 bits y yo sumo 0, 1, 1 más por ejemplo 1, 0, 1 esto me da 1 más 1 me da 0, me llevo 1 más 1 me da 0, me llevo 1 esto me da Así.

Esto era el 3. Esto era el 5. ¿No? Ahora si sumo 0, 1, 1 con 1, 0, 0, que es el... Esto es 3 más 4, que me tiene que dar 7. Esto es 1, 1, 1. Fíjense que yo aquí tuve un acarreo, me llevé uno hacia un siguiente bit. Mientras acá el acarreo, este acarreo fue uno y este acarreo fue cero.

## 01:00:45 – 01:05:45

¿Qué pasa con el ocho? El ocho no puedo representarlo en tres bits sin signo. ¿Por qué? El ángulo de representación tres bits, ¿cuánto es? De 0 a 7. Entonces, que este resultado me haya dado mal, me dio 0, era esperable porque la suma, que es 8, no es representable en 3 bits en representación binaria. ¿Cómo puedo dar cuenta de que el resultado me va a dar mal? Como dijo el compañero, me doy cuenta mirando...

el último acarreo, el acarreo que saldría fuera del número. Si el acarreo que saldría como más significativo por encima de los n bits es 0, como en este caso, no tengo problema, el resultado es representable y por tanto el resultado está bien. Pero si el acarreo es 1, eso significa que tengo un bit significativo distinto de 0 y por tanto ese bit significativo tendría que formar parte del número resultado, porque en definitiva esto es, si yo supusiera que estos son números en base 2, lo que me quiere decir que en base 2, el 8, pues dice cuántos bits va a ser representado. 4. Si yo me quedo con los últimos 3, el resultado va a estar mal.

Quiere decir que si hay un bit significativo distinto de 0, estoy en problemas. Y eso se ve viendo el último acarreo. Eso se llama el carry. Se toma la palabra de inglés carry, que es acarreo. El carry es algo que el hardware de las computadoras tiene implementado. O sea, es una salida del hardware de las computadoras que después el programador y todo lo demás va a poder consultar de manera que vamos a ver en el curso. Y lo que define el carry, en definitiva, es igual al valor del último carreo.

Esto es el carry, también representado muchas veces con la letra C. El carry. Bien. ¿Cómo nos damos cuenta... La misma situación en caso de complemento a 2. Si tuviéramos representación complemento a 2. El carry. El carry. O sea, el último acarreo. ¿Es una indicación de que el resultado es equivocado? ¿Qué? Exacto.

Si tenés dos negativos, no es siempre, pero si tenés negativos te va a dar de que muchas veces te vas a llevar el mundo para afuera y el resultado puede estar bien, efectivamente. Si ustedes revisan el ejemplo que hicimos, creo que hice el menos uno, menos dos, más menos dos, queda bien, da menos tres y tiene un acarreo hacia afuera. A su vez, hay situaciones de acarreo hacia afuera que indica que están mal. Por ejemplo, si sumo tres más dos en complemento a dos de tres bits, ¿Tengo acarreo o no tengo acarreo? No tengo acarreo y el resultado es incorrecto, porque el 101 es un negativo.

Entonces claramente el acarreo, el último acarreo, no es una indicación de que si el resultado es representable o no. Por lo tanto, en complementado se va a usar otro concepto que se llama overflow. Que se representa con la letra O y también es... Un valor binario, 0, 1, si está en 0, quiere decir que el resultado es correcto. Si está en 1, quiere decir que el resultado es erróneo. Igual que el carry.

## 01:05:45 – 01:10:44

Si el carry está en 0, el resultado es correcto. Si el carry está en 1, el resultado es incorrecto en representación binaria. Para complementados, si el overflow está en 0, el resultado es correcto. Si el overflow está en 1, el resultado es errado. Ustedes van a tener en el práctico la posibilidad... de establecer cuál es la expresión del overflow. O sea, cómo calculo el overflow en función de la representación en complemento a 2 de 2 operandos. Una pista. Dijimos que el último acarreo no es. La pista es que no es, pero participa.

O sea, el último acarreo tiene que ver con el overflow. O sea, el último acarreo, el que sale para fuera, digamos, de la representación, no es directamente el overflow, pero influye en el valor del overflow. Pueden aprovechar este fin de semana para encarar la ecuación del overflow y determinar en función de los bits que tenga la representación de los operandos, si se va a dar o no una situación de que el resultado de la operación con las representaciones va a estar representando el resultado o no en función de que el mismo esté dentro del rango de representación. Gracias. Fíjense en que la existencia del carry y del overflow como indicaciones de que el resultado no es representable, refuerza el concepto de que una cosa son los números en base 2, los números expresados en binario, y otra distinta son las representaciones ya sea en binario, en complemento a dos, en lo que sea, de los números que van a ser los que se procesen en el hardware de las computadoras.

Lo que va a hacer el hardware de una computadora es implementar la aritmética binaria, tanto para la suma como para la multiplicación. Y además de esa aritmética binaria, va a entregarle al programador, va a informar al programador de el overflow y del carry. Ahora bien, fíjense en un detalle importante. La computadora cuando hace la operación, hace la misma, exactamente la misma operación, ya sea que se trate de números en representación binaria o números en complementados. De hecho, La computadora cuando hace la cuenta, cuando hace la suma, no sabe si está sumando enteros sin signo, representados en representación binaria, o enteros con signo, representados en complementados.

Él hace la aritmética binaria e informa el acarreo e informa el overflow en forma simultánea. ¿Para qué hace eso? Para que sea el programador el que defina

## 01:10:47 – 01:15:48

qué le interesa considerar. Si está usando representación binaria, le va a importar la indicación de carry, que es la indicación de que la operación resultó, digamos, mal por un problema de representación. Y en caso que esté usando números enteros con signos complementados, va a ignorar El carry porque no le va a servir como indicación y va a usar el overflow como indicación del error. Pero la computadora hace siempre lo mismo. Suma en binario. Y calcula el carry y calcula el overflow. El carry como el último carreo, el overflow con la expresión que ustedes van a encontrar cuando resuelvan el práctico.

Y eso es lo que hace siempre la máquina. Son los programadores que dicen, esto que estamos haciendo ahora, que estamos procesando en este momento, son números incomplementados, por lo tanto tienen signos. Por lo tanto me importa fijarme el overflow para saber si hubo problemas o no con la operación. O dicen, ahora estoy trabajando con enteros sin signos, con unsigned signos. Y entonces me voy a fijar solamente en el carry para saber si hubo problemas con la operación. ¿Se entiende? Recuerden, la máquina opera con ceros y unos. Y en el caso, diríamos, de las operaciones aritméticas, lo que hace es emplear la aritmética binaria sobre ceros y unos.

Punto. No sabe si son... Números positivos, o sea, naturales, en expresación binaria. No sabe si son números en complementa 2. No sabe si son números en valor absoluto y signo. No sabe si son letras. O sea, yo puedo pedirle al hardware, a la computadora, que sume los códigos binarios de dos letras. ¿Por qué? Porque son ceros y unos. ¿Tiene sentido sumar códigos binarios de letras, de caracteres?

Y en principio es una operación muy rara, ¿no? O sea, por lo menos no está definida habitualmente la operación sumar caracteres. ¿No? A más B, ¿qué da? Como letras, ¿no? Acá va como un dígito hexadecimal, sí tiene sentido. X más Z, ¿qué da? No sé. No es una operación definida. Pero si yo le presento, si yo le pido a la máquina en bajo nivel, no estoy hablando de lenguajes de programación tipados o fuertemente tipados que hacen control de tipos y no me dejan sumar letras.

Pero el hardware de la máquina en sí, cuando estoy al nivel del lenguaje de máquina, lo que es allá abajo de todo... programador de bajo nivel, me deja hacer cualquier cosa. Yo le digo, tomá esta colección de 0 y 1 y sumále esta colección de 0 y 1. ¿Qué le estoy dando a sumar? Es un problema del programador, no es un problema de la computadora. No es un problema del hardware que hace el cálculo. Eso hay que tener mucho cuidado porque en los lenguajes de alto nivel eso está resuelto. Quien escribió el compilador de lenguaje y demás se preocupó por que el programador no cometa ese tipo de errores. Y que las operaciones que haga sobre los datos sean consistentes con los datos como están definidos.

Cuando uno trabaja muy cerca del hardware, esos controles no existen. Y entonces uno tiene que tener todas las precauciones y tomar todos los recaudos para no hacer cosas que sean incoherentes. Bien. Bien. ¿Alguna pregunta hasta ahora? Del tema de este números, complemento a dos, binario, ¿todo claro? Yo insisto, esto parece fácil, es difícil, créanme. Es difícil entender, entender no, es difícil aprender, o sea, internalizar cosas. el concepto de que una cosa es una representación y una cosa es un número.

Una cosa es operar con unos y ceros y otra cosa es ¿qué estoy haciendo realmente en esa operación? ¿Estoy obteniendo un resultado consistente, coherente? Eso es bastante difícil de asimilar. Y en especial porque parece fácil.

## 01:15:48 – 01:21:05

Uno lo mira y dice, ah, no, está bien, eso sí, uno, listo. Sumo, tato, barro. Ya se van a encontrar con alguna dificultad. Bien. Vamos a continuar con el tipo entero. Vamos a ver alguna otra representación del tipo entero. Hasta ahora, las representaciones que vimos, todas tenían una característica, que era, estábamos hablando de un número, cierto número n de bits. ¿Pensando en qué? Pensando en que el hardware de las computadoras típicamente define lo que se llama el tamaño de su palabra.

El hardware está previsto para trabajar con 8 bits, con operandos de 8 bits, con operandos de 16 bits, con operandos de 32 bits, con operandos de 64 bits. Entonces tienen su sumador binario, su multiplicador binario, previsto para manipular esos largos de representación, típicamente 8, 16, 32, 64. Si ustedes se pueden afijar, bueno, especialmente con 64 bits, como que ya llegamos a un rango de presentación más o menos razonablemente amplio. Pero con 32 bits, ¿no? ¿Cuál es el máximo número que puedo presentar en representación binaria de 32 bits? Más o menos.

Hay una forma fácil de calcular eso para dar un número aproximado. Es usar un truco, que es 2 a la 10, ¿cuánto es? ¿Qué? 1.024. 1.024 es más o menos 1.000, para redondear. ¿No? ¿No? 32. Estoy diciendo, ¿cuál es el número? ¿Cuánto valen decimales el número, más o menos?

No entendí lo que dijiste. No importa. Volvímonos. ¿Cuánto es más o menos, hablando en plata, 2 a la 32? 32. Eso es 2 a la 10 por 2 a la 10 por 2 a la 10 por 2 a la 2. O sea, es 1.024 por 1.024 por 1.024. Es 1.000 por 1.000 por 1.000.

Y por 2 a la 2, que eso es 4. Entonces, aproximadamente, 2 a la 32 es 4.000 millones. ¿No? Más o menos. Bien. 4 mil millones es un número interesante, por ejemplo, para que sea el saldo de tu cuenta en dólares o algo por el estilo. Pero, por ejemplo, cosas que no puede representar. El 2, el 3, el 4. Bien. Por ejemplo, ¿quién dijo? La población mundial.

¿La población mundial cuánto es? 7 mil y pico de mil millones, ¿no? No puede representar el Producto Bruto Interno de Uruguay, no puede representar la deuda pública de Uruguay, para pensar cosas positivas y cosas negativas. ¿No? Este... no puede representar los segundos que van a pasar entre una fecha de 1970 y una fecha de 2036. Y ustedes dirán, ¿y eso por qué?

Hay un tema interesante. que es el sistema operativo UNIX, y por tanto el Linux, que es su herencia, representa el tiempo como los segundos que pasaron desde que crearon el UNIX, que fue en 1970. Y lo expresa en 32 bits. Y resulta que si uno calcula los segundos que entran en 32 bits y lo pasa años, termina que en el 2036 va a dar Carrie. Por lo tanto, va a volver a 1970. Si ustedes están trabajando con Linux en 2036, tengan cuidado.

## 01:21:05 – 01:26:03

Eso me acuerdo porque había un cuento de ciencia ficción, un cuento corto, que era para informáticos. que trataba de la conversación entre dos entidades cibernéticas, o sea, mitad humano, mitad robot, en el 2036, donde recordaban que su linux embebido en el sistema de manejo cerebral tenía el problema de que dentro de unos días iba a ser de acarreo y se iba a resetear al cerebro. al 70, con lo cual efectivamente es un problema parecido al de año 2000, que dio mucho trabajo, mucha gente para corregir los sistemas del año 2000. En el año 2016 va a haber laburo para corregir los sistemas de tiempo de los sistemas basados en UNIX. Bueno, volviendo al tema.

32 bits... No es mucho. Ahora con 64 podríamos estar más tranquilos, más protegidos. Pero desde hace tiempo, desde que las computadoras tenían 8 bits o 16 bits, se necesitó manipular enteros más grandes. Y una forma de hacerlos es el tipo o los tipos que vamos a ver a continuación, las representaciones que vamos a ver a continuación. La primera que vamos a ver es la representación decimal. La representación decimal lo que hace es representar a un número por el string de su expresión en base 10.

O sea, usa una cadena de caracteres. que sea su expresión de base 10 incluyendo el signo. O sea, el menos adelante, el guión, que es un carácter especial, un carácter de puntuación especial, es el signo del número. El más también se acepta como positivo. Si no tiene signos, asume positivo, igualito que en la escritura normal del número. Y luego siguen todos los dígitos decimales expresados en caracteres. Codificados en el sistema de codificación de strings que esté usando el sistema. Por ejemplo, representación, código binario del 1, 2, 3, del 123. En representación tipo decimal, vamos a asumir que el sistema usa ASCII Z para los strings.

Díganme cuál es el código binario de estos. ¿Cero? ¿Cero? No. Sí, sí, no. Sí, arranca igualito que escribís. Dije, esto se presenta por el string 123. Y ese string estamos asumiendo que lo representamos en ASCII Z. Pregunto, ¿cuál es el código binario de este número? 0, 0, 1, 1, 0, 0, 0, 1. ¿Esto qué es? 0, 0, 1, 1, 0, 0, 0, 1.

También se puede escribir como el 0, X, 30 y 1. ¿Qué es eso? Es el carácter 1 en ASCII. Bueno, el resto es fácil, ¿no? Si ya sé cuál es el carácter 1. ¿El 2 cuál es? Es el 0011 0010. Este, que es el 0x30, 32, es el carácter 2. Luego viene el 0011 0011, o sea que es el 0x33, que es el carácter 3. Y después, ¿cómo termina?

Todos ceros. 0, 0, 0, 0, 0, 0, 0, 0. Que este es el nulo. O si quieren, es el 0x00. Esto es el carácter 1, esto es el carácter 2, esto es el carácter 3 y esto es el carácter nulo.

## 01:26:10 – 01:31:07

¿Perdón? El último es el... Todos ellos. El carácter null. Porque dije, voy a representarlo como un string, que sea su expresión en base 10. Como es un string, tengo que definir en qué sistema de codificación voy a usar el string. Estoy asumiendo que estoy usando el XZ para el string. Por tanto, termina en null. Y como es ASCII Z, está en ASCII. Entonces el 1 es el 00110001. El 2 es el 00110010. El 3 es el 00110011.

Y finalmente el nulo es todos ceros. 0000000. ¿Ok? ¿Se entendió? Si ustedes tuvieran que operar... Primera cosa. El hardware no implementa operaciones sobre el tipo... Sobre la representación decimal. Por lo tanto, el programador que quiere usar representación decimal tiene que implementar rutinas que hagan las cuentas. ¿Cómo harían ustedes... Las cuentas.

¿Cómo sumarían dos números en representación decimal? Sí. Exacto. Y caes en el cuaderno. No me estaba acostumbrado a hacerlo en el cuaderno y a asumir varias cosas que hacen en el cuaderno. Pero tenés que expresarlo en un algoritmo ahora. Tenés que llevarlo en un algoritmo. Carácter a carácter empezando de dónde? De el dígito que está más a la derecha. O sea, del fin de la cadena.

Y ahí tengo que hacer la cuenta con los dígitos representados por los caracteres, tengo que determinar si hubo acarreo decimal o no y en función de eso pasar al siguiente dígito para sumar 1 o sumar 0. Y así, la cuenta que hago en decimal la tengo que hacer yendo de... derecha a izquierda, o sea, tengo que recorrer ambos strings hasta encontrar el final de ambos y luego empezar a venir hacia el principio de los strings. Teniendo en cuenta que cuando se termina el más corto, tengo que asumir que hay ¿qué?

Que hay ceros. O sea, tengo que continuar asumiendo que son ceros en el sumando más corto. Por supuesto, esto es una suma, es una resta. En vez de sumar, tengo que hacer la resta. Pero también tengo que comenzar por el dígito menos significativo, que es decir, por el final del string, y recorrerlo hasta el comienzo. Rellenando con ceros a la izquierda del más corto. O asumiendo que están. Ahora bien, ¿Cómo hago para sumar los dígitos representados por los caracteres dígitos?

O sea, los números representados por los caracteres. A ver, supónganse que voy a sumar 120. Vamos a sumar más chiquito, ¿no? Otra, 123 más 1, ¿no? En realidad, lo que va a tener, eso va a ser el 1, 2, 3, y va a tener el 1. En principio va a tener esos dos strings, ¿no? Va a tener una indicación al comienzo de este string, una indicación al comienzo de este. Voy a recorrer este string hasta el final, llego acá. Voy a recorrer este string hasta el final, llego acá. Ahora bien, lo que tengo acá, ¿qué es?

## 01:31:10 – 01:36:10

Es el código binario del 3, que es 00110011. Cuando llego acá, ¿qué tengo? Tengo el código binario del 1, que es el 00110001. Si yo sumo así de una, sumo alegremente, ¿qué sucede? ¿Qué? ¿Sabés qué cosa? Obviamente. Bien. Sí, está bien, va a estar en la suma. No, no, sí, depende de qué.

Pero en principio estaría bien. Hay un caso que no. O dos casos que no. Ahora bien, entonces yo no puedo sumar tan directamente porque tengo este tema acá. Entonces lo primero que tengo que hacer es convertir esto al valor de los dígitos. Entonces yo tendría que pasar esto a que fuera el 0001 y esto en realidad... Esto tendría que convertirlo en el 0, 0, 0, 0, 0, 0, 1, 1.

Y este convertirlo en el 0, 0, 0, 0, 0, 0, 0, 1. ¿Cómo puedo hacer esto? O sea, ¿cómo puedo procesar el carácter 3 para convertirlo en el número 3? Hay dos maneras. Para hacer esto tengo dos maneras. Una es hacer esta cuenta. Por supuesto, si fuera en un lenguaje fuertemente tipado no me va a dejar restar caracteres. Pero recuerden que el hardware no controla esto. Esto lo controlan los lenguajes.

Por tanto, yo al hardware le puedo decir, restame el carácter 3. En realidad no le voy a decir carácter 3, voy a decir, restame 0011 0011 de 0011 0000. Queda esto. O sea, es 0... 0, 1, 1, 0, 0, 1, 1, 0, 0, 1, 1, 0, 0, 0, 0. ¿Cómo va esta resta? Da 1, 1, 0, 0, 1, menos 1 da 0, 1, menos 1 da 0, 0, 0. Efectivamente, la resta del carácter...

Si yo resto el código binario del carácter 3... le resto el código binario del carácter 0, me da el número 3. ¿Por qué? Bueno, por la propiedad de que los códigos binarios ASCII de los números tienen los 4 bits más significativos todos iguales. Son todos 0, 0, 1, 1. Y los 4 bits menos significativos son el número. representado por el carácter. Si yo lo resto, lo resto siempre el cero, como es el primero de la serie, me da la diferencia entre el código enario del carácter 3, 4, 5, 7, lo que sea, y el carácter cero, que justamente es el número.

¿Se entiende? Bien. La otra manera es al código binario del 3 hacer una operación que se llama AND bit a bit que la vamos a ver más en profundidad más adelante pero el AND bit a bit es una operación que aplica la regla del AND a cada uno de los bits A cada pareja de bits 1 a 1. La regla AND, vamos a verla más adelante en la algebra de Boole, cuando veamos el tema de la algebra de Boole, dice que 0 AND 0 es 0, 0

## 01:36:13 – 01:41:12

AND 1 es 0, 1 AND 0 es 0 y 1 AND 1 es 1. Por lo tanto, si yo a esto le hago el AND Con esta y valor hexadecimal, sucede esto. 0, 0, 1, 1, 0, 0, 1, 1. Y el AND, este es el menos. Acá es el AND con 0, 0, 0, 0. Y el F es todos 1, ¿verdad? 1, 1, 1, 1. Queda esto. Dado que el AND... da uno solamente cuando los dos son uno y el resto da cero.

Este da uno acá, este da uno acá y todo el resto da cero. Por tanto, si hago esta operación que se llama and bit a bit y que vamos a ver más en profundidad, luego obtengo el mismo resultado. La operación and bit a bit... del número 15, por decirlo así, del código binario que es un número 15 en binario, con el carácter 3 me da también el número 3. Entonces, yo lo que tengo que hacer para hacer esta suma, esta operación decimal, tengo que ir a este... al número 3, quedarme con el, perdón, al carácter 3, quedarme con el número 3 a través de restarle el 0 o hacerle el AND bit a bit con 0x, 0f.

¿Hacer lo mismo? Sí. ¿Perdón? Nada. Representa 0, 0, 0, 0, 1, 1, 1, 1. En realidad, adelantemos, eso se llama máscara. El 0x0f se llama una máscara. ¿Por qué? Porque si te fijás por la característica del AND, que es 1 AND 0 es 0 y 1 AND 1 es 1... Eso hace que, si yo tengo un cierto número que tiene unos, y le hago el AND contra otro número, lo que hago es quedarme con el valor de los bits del otro número, donde la máscara vale 1.

Una máscara 0x, 0f, lo que hace es quedarse con los últimos 4 bits del número al cual le aplico esa máscara, le aplico ese AND. Hacer el AND de un carácter, en este caso un dígito, carácter dígito, con 0x0f, o sea, con el 00001111, lo que hace eso es quedarse con los últimos 4 bits del carácter, del código binario del carácter, que casualmente son el valor del dígito decimal representado por el carácter. ¿De acuerdo? Bien, una vez que obtuve el número, ya sea restándole 0 o restándole lo que sea, o haciendo la máscara a la operación ambientavit, lo que hago es hago la suma. ¿Qué tengo que hacer a continuación? Tengo que fijarme si el resultado de esa suma es qué.

Es mayor a 9. Bien. Si no es mayor a 9, ya tengo el dígito de la suma. Sí, sí, sí. Yo dije, me quedo con el 3, me quedo con el 1, o sea, me quedo con el valor de este dígito, me quedo con el valor de este dígito, ahí lo sumo. Me fijo si el resultado es menor o igual a 9. Si es menor o igual a 9, ya está. Ya está hasta el punto de no más.

¿Qué tengo que hacer ahora? Tengo que sumarle el 0. O sea, una vez que tengo el resultado, entonces le sumo el 0 o

## 01:41:14 – 01:46:18

le hago el OR. Bit a bit con el código binario que es 0, 0, 1, 1, 0, 0, 0, 0. La operación OR bit a bit lo que hace es aplicar la regla del OR, que vamos a ver después en la escala de Google, es 0 OR 0 es 0, 0 OR 1 es 1, 1 OR 0 es 1, 1 OR 1 es 1. La regla del O. Cualquiera que sea 1, el resultado es 1. ¿Ok? El AN es la regla del I. Solo si los dos son 1, 1 y 1 es 1.

Entonces... Una vez que tengo el resultado, el valor del dígito que yo quiero, lo convierto en carácter a través de una de estas dos operaciones. Tengo estas dos chances. O le sumo el carácter cero o le hago velar el OR bit a bit con esa máscara o con ese valor. Que fíjese en el 0x30. ¿Es el código binario de quién? Es el código binario del carácter cero. Bueno, si te da mayor que 9, ¿qué tenés que hacer? Tenés que restarle 10 a lo que te dio y hacer esto y llevarte 1 para el que viene.

¿No? O sea, si el resultado me dio mayor que 9... Me tengo que quedar con el módulo 10 del resultado. Tengo que restarle 10 para quedarme con el dígito que tengo que colocar en la parte baja. Y llevarme 1 para el siguiente dígito, el que viene a continuación. La suma siempre es la 2, no entendí. Ah, no, estoy haciendo un algoritmo para sumar dos números. Si querés sumar tres números, hace primero la suma de dos y después suma el otro. Tenés un resultado, hacela por sumas sucesivas. Normalmente, yo no implemento la suma de múltiples operandos. Implemento la suma de dos operandos mediante un algoritmo y después lo reitero con resultados intermedios.

¿Preguntas? ¿Se entendió? Bien. ¿Qué crítica le podrían hacer ustedes a la representación decimal? Tiene una gran ventaja. La representación decimal rompe esa barrera que teníamos de los 32 bits, los 64, etc. Y en principio, mientras tenga memoria en la computadora, puedo escribir los números tan grandes como quiera. Ojo. Siempre van a ser representaciones, porque siempre voy a estar acotado por algo.

En el caso de las representaciones que vimos antes, por la cantidad de bits que manipula la máquina en su palabra. En el caso de la representación decimal, por la cantidad de caracteres que puedo almacenar en la memoria de la máquina. Siempre estoy en un límite. Solamente que este límite es mucho más flexible, en función de la memoria que tenga disponible, que la memoria siempre va a ser un recurso finito, se va a acabar en algún momento, pero, bueno, la puedo agrandar dentro de las características de la máquina y tendré números más grandes. Esa es la gran ventaja. Ahora bien, a esta forma particular de representación, ¿qué crítica ustedes podrían hacerle?

Bueno, si lenta, sí, sin duda. Es lenta. Pero hay un poquito más... ¿Qué? Está bien, tampoco voy a presentar irracionales en complemento a 2 ni en valor y signo, ¿no? Por eso. Por ahora, nosotros nos estábamos viendo tipo entero. O sea, por ahora no vimos el tema del problema del fraccional, cómo representamos números fraccionales o reales. Entonces, por ese lado no.

## 01:46:18 – 01:51:16

Sí. Se hacen así. Así no. A ver, la multiplicación se hace con el algoritmo de la escuela también. O sea, yo los algoritmos que ya conozco los aplico en forma de strings con esta precaución de que tengo que quedarme con los 4 bits menos significativos para saber el valor y después reconstruir el resultado y llevarme uno y todas esas cosas que tengo que hacer. implemento las operaciones que me enseñó la maestra y funciona. ¿Qué problema tiene el principio? Exacto. Bien, demoramos un poco pero el compañero llegó.

Se ve que usted nació en una época que la memoria es barata y no hay problemas con la memoria, pero en realidad cuando esta representación se empezó a usar, las máquinas tenían poca memoria y cada byte era, digamos, un sufrimiento tenerlo. Estamos hablando de máquinas de 4 kilobytes, o máquinas de 1 kilobyte, o máquinas con muy poca memoria. Entonces lo primero que uno observa dice, ¿y para qué estoy desperdiciando en repetir el 0011 al principio de cada carácter? ¿Para qué hago eso? Es un desperdicio. Entonces a alguien se le ocurrió...

La representación decimal empaquetado. También conocida como BCD. BCD es por Binary Code Digit. Dígito codificado en binario. o dígito, sí, dígito codificado. La representación decimal empaquetado lo que hace es representar un número n por la sucesión de los valores de sus dígitos en base 10.

O sea, parto de la expresión en base 10 de ese número y considero los códigos binarios asociados a el valor de los dígitos. No el carácter dígito, sino el valor. Y llevado a 4 bits. Porque para representar todos los dígitos decimales, ¿cuántos bits preciso? 4. Porque el 8 vale 1000 y el 9 es 1001. Entonces expreso en 4 bits el valor de cada dígito de la expresión en base 10. Y eso tira. Es el número...

en empaquetado. Con una salvedad o una precisión. Antes yo tenía el null para darme cuenta que el número terminaba. Ahora, si yo tengo que representar el número cero, en código, en representación de símbolo empaquetado. ¿Cuál sería la representación en principio? Sería 0000 y para completar el byte tendría que poner 0000. ¿No? La representación del número 0 se confundiría Con la marca de fin de esto.

O sea, lo que estoy intentando decir en realidad es lo inverso. No puede usar el 0 como marca de fin. ¿Y cómo sé cuándo termina el número, entonces, en el sistema empaquetado? Sí. El 1, 1, 1, 1. Sí. Bien, por ahí viene. Lo que se hace es a los dígitos decimales

## 01:51:20 – 01:56:20

se los termina con 4 bits de una codificación especial que indica simultáneamente el final del número empaquetado, el número decimal empaquetado, y el signo del número. Y para eso se usan los códigos de 4 bits que no representan dígitos decimales. Por ejemplo, se puede usar el que dijo el compañero, que es el F, que es el todos unos. También se usa el C, que es el 1100. Es decir, hay varias convenciones para estos últimos cuatro bits. Pero aquí va fin más signo.

Por ejemplo, si es 1100 significa fin positivo. Y si es 1, 1, 1, 1, significa fin negativo. Entonces, por ejemplo, el código binario que representa el 1, 2, 3, en esta representación sería 0, 0, 0, 1, 0, 0, 1, 0. 0, 0, 1, 1. Como es positivo, 1, 1, 0, 0. Sí. Le pones un 0 al principio. O sea, rellenás con 0 hacia la izquierda. ¿Cómo opero?

con estas representaciones. ¿Cómo opero con números representados en decimal empaquetado o BCD? Y el algoritmo va a ser muy parecido al que vimos para el tipo decimal. La diferencia ahora es tengo que usar la operación para quedarme con el dígito que está representado a la derecha y a la izquierda de cada byte. Acá nosotros estamos asumiendo algo que capaz que conviene decirlo en forma explícita, que es, en todas las computadoras modernas las que nos interesa estudiar, la unidad básica de manipulación es el byte.

O sea, son los 8 bits. Entonces, normalmente las computadoras me dan facilidades para acceder a un byte. Pero luego, como aquí en cada byte tengo dos dígitos, yo tendré que hacer alguna cosa para manipular los dos dígitos por separado. Algunas computadoras o algunos procesadores, como por ejemplo el procesador Intel, el 8086 y toda la familia que vino después, tienen cierta asistencia por hardware para hacer esto más fácil. Y dejan hacer esto. Dejan, digamos, permiten hacer la suma directa de 2 bytes, de los códigos binarios correspondientes al sistema empaquetado, como si fueran números.

O sea, te dejan sumar directo.

## 01:56:23 – 02:01:24

Si vos sumás directo, o sea, sumás directo, por ejemplo... No sé. 0, 0, 0, 1, 0, 0, 1, 0. Y le sumo el 9, por ejemplo. El 0, 0, 0, 0, 1, 0, 0, 1. ¿Qué sucede? En ese ejemplo es más controlado porque... Lo que usé en este ejemplo es que lo que da acá es 1, 1, 0, 1, 1, 0, 0, 0. El resultado que da no está bien. ¿Por qué no está bien? ¿Por qué?

Porque aquí a 9 más 2, ¿qué me da? Me tendría que dar 1 y me llevo 1. ¿No? Entonces, lo que hace Intel es facilitar una operación adicional que se llama el ajuste. Que lo que hace es revisar qué es lo que dio y pasar de esto a esto. No, front. esta operación en realidad hace dos cosas la operación de ajuste lo que hace es le resta 10 y le suma 1 a esto y a su vez también calcula apropiadamente el acarreo porque esto mismo que me pasó acá me podría haber pasado acá Acá hice el ejemplo en la parte baja, pero podría haber sucedido en la parte alta o inclusive podría haber sucedido en los dos lados.

Lo que hace la operación de ajuste es, le resta 10 y se lleva 1 dentro del byte o le resta 10 y se lleva 1 para afuera del byte, para poder encadenar la operación. Bueno, si ustedes no están trabajando con la operación ajuste decimal de Intel, lo que tienen que hacer es hacer la operación dígito a dígito, igual que hicimos allá, solamente que ahora no tengo la posibilidad de restar cero, de restar el carácter cero para quedarme con el valor de dígito. Ahora lo que tengo que hacer es manipularlo a través de las operaciones de máscara. Entonces... dado un byte el byte and 0x 0f me da el dígito menos significativo y el byte AN0XF0 dividido 16 me da el dígito más significativo.

¿Por qué puse el dividido 16? Te quedan cuatro primeros y cuatro ceros acá. El código binario del dígito más significativo y cuatro ceros. Para quedar esto acá, tengo que eliminar cuatro ceros. Una operación que ya conviene pensar es dividir por dos un número binario. ¿Qué equivale a ser qué? ¿Perdón? Sí. ¿Y eso cómo se hace?

Se le saca el último dígito, se corre

## 02:01:25 – 02:05:53

un lugar a la derecha. Entonces, para correr cuatro lugares a la derecha, ¿qué tengo que hacer? Tengo que hacer dos a la cuatro. Dividir por dos a la cuatro. ¿Dos a la cuatro cuánto es? Dieciséis. Esta operación, dividir 16, es la misma operación que desplazar el número cuatro lugares a la derecha. La doble flechita es la expresión en lenguaje C para la instrucción desplazar o correr o mover a la derecha.

Y 4 es el número de bits de dígitos binarios que estoy moviendo el número. Cuando estoy trabajando a nivel del hardware, digamos, cuando estoy trabajando bien abajo, en bajo nivel, lo que se llama... Es mucho más eficiente emplear las operaciones de corrimiento que tiene implementado el hardware que la división. Porque la división es una operación compleja que no siempre está implementada en hardware. Y entonces tendría que hacer un algoritmo para hacer la división. En cambio, siempre está implementada la operación de desplazamiento. Porque es una operación muy sencilla.

Es correr para un lado. ¿Se entiende? A su vez, una vez que tengo el resultado, tengo los dos dígitos, sumé la parte baja y la parte alta, ¿qué tengo que hacer? Tengo que armarlo, ¿no? La parte baja va directa. ¿Y cómo hago para la parte alta del byte? Tengo que hacer la operación inversa de esta. En vez de dividir por 16, ¿qué tengo que hacer? Tengo que multiplicar por 16. Multiplicar por 16, ¿a qué equivale? A la operación desplazamiento hacia la izquierda de cuatro lugares.

Entonces, en realidad, lo que va a suceder es que yo voy a hacer dígito high desplazado 4 más dígito low. El dígito de la parte de arriba del byte lo desplazo 4 a la izquierda, 4 para la izquierda, y le sumo, o le hago el OR, es lo mismo, del dígito de la parte baja. Acá estoy hablando ya de los resultados, ¿no? Estoy hablando del resultado.

Una vez que calcule la parte baja del resultado y la parte alta del resultado de ese byte, armo el código binario de ese byte del resultado de esta forma. Y luego lo que hago es pasar al siguiente dígito o a la siguiente pareja de dígitos de cada uno de los sumandos. Teniendo cuidado de llevarme el acarreo. Yo tengo que ir calculando mi acarreo. No se olviden que estoy haciendo la cuenta con el algoritmo de me llevo uno o no me llevo nada.

¿Se entiende? ¿Sí? Bien. El lunes viene Gustavo Brown a dar teórico porque yo no estoy en el país. Nos vemos de nuevo el viernes. El lunes siguen con esto.
