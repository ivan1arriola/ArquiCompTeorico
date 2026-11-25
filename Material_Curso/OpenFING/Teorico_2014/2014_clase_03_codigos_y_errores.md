---
id: "T02_2014_clase_03_codigos_y_errores"
curso: "Arquitectura de Computadoras"
categoria: "por_tema"
tema_codigo: "T02"
tema: "Representación de datos y codificación"
tipo: "teorico_2014"
anio: 2014
numero: 3
titulo: "Clase 2014 #03: Códigos y errores"
duracion: "02:10:10"
fragmentos: 26
subtitulos: 1734
palabras: 12089
fuente_vtt: "OpenFING/Teorico_2014/vtt_originales/2014_clase_03_codigos_y_errores.vtt"
archivo_jsonl: "OpenFING/Teorico_2014/2014_clase_03_codigos_y_errores_fragmentos.jsonl"
---

# Clase 2014 #03: Códigos y errores (2014)

- **Tema:** T02 — Representación de datos y codificación
- **Tipo:** Clase teórica (2014) | **Año:** 2014 | **Duración:** `02:10:10` | **Fragmentos:** 26 | **Palabras:** 12089
- **VTT original:** `OpenFING/Teorico_2014/vtt_originales/2014_clase_03_codigos_y_errores.vtt` | **JSONL RAG:** `OpenFING/Teorico_2014/2014_clase_03_codigos_y_errores_fragmentos.jsonl`

> **Nota para agentes de IA:** Transcripción automática depurada en párrafos sin invención ni corrección académica del texto hablado. Contrastar términos técnicos contra `02_Apuntes_Teoricos/` y citar `id` + marca temporal.

## Índice de bloques (5 min)

| Bloque | Rango | Palabras | Inicio texto |
|---:|---|---:|---|
| `p001` | `00:00:18 – 00:05:17` | 608 | Bueno, esperemos que este fin de semana no haya borrado todo lo que vimos l... |
| `p002` | `00:05:19 – 00:10:22` | 655 | a un sistema de distancia 2. Por lo tanto, es capaz de detectar el error de... |
| `p003` | `00:10:22 – 00:15:22` | 568 | La verificación de suma o suma de verificación consiste en, dado un conjunt... |
| `p004` | `00:15:24 – 00:20:26` | 582 | te asegura cambios normalmente en ráfaga. Quiere decir que cambian varios j... |
| `p005` | `00:20:31 – 00:25:29` | 469 | Y así, ¿no? Va a haber un cierto conjunto de, llamémosle, M bits a transmit... |
| `p006` | `00:25:32 – 00:30:33` | 555 | Es divisible entre G de X, efectivamente. Bueno, entonces lo que hago es, e... |
| `p007` | `00:30:42 – 00:35:40` | 565 | No, ¿por qué? Porque aquí, digamos, el término de menudo orden, ¿cuánto val... |
| `p008` | `00:35:43 – 00:40:42` | 515 | No, por ejemplo, para mensajes de 4.096 bits, como son los sectores de disc... |
| `p009` | `00:40:43 – 00:45:48` | 471 | Ahora nos vamos a preocupar solamente de los sistemas de codificación sin c... |
| `p010` | `00:45:48 – 00:50:51` | 440 | actual Internet, que era en ese momento una red bastante básica de intercon... |
| `p011` | `00:50:51 – 00:55:49` | 351 | estoy hablando de un código binario? Por simplicidad. En realidad, lo que y... |
| `p012` | `00:55:56 – 01:00:58` | 452 | O sea, los 32 primeros códigos binarios del código ASCII, los que correspon... |
| `p013` | `01:00:59 – 01:06:03` | 483 | Empezaron a hacer una bolita que giraba y pegaba. Después hicieron cosas má... |
| `p014` | `01:06:03 – 01:11:04` | 532 | que uno las combinaba... para configurarla. Le empezó diciéndole, bueno, ah... |
| `p015` | `01:11:04 – 01:16:06` | 449 | ¿no? Tener algo recuadrado, tener tablas o cosas por el estilo. ¿Se entiend... |
| `p016` | `01:16:08 – 01:21:11` | 523 | Entonces, lo que pasó es que los fabricantes de impresoras, en particular l... |
| `p017` | `01:21:11 – 01:26:11` | 355 | usando en el lector es otro. Entonces, como no se entienden y no siempre la... |
| `p018` | `01:26:30 – 01:31:22` | 321 | De a uno, por favor, que no se atropellen. ¿Cómo es que acabamos de explica... |
| `p019` | `01:31:34 – 01:36:40` | 465 | Importante. En M bits. M o N es que uso en las notas. No uso N, minúscula. ... |
| `p020` | `01:36:41 – 01:41:38` | 454 | caso. La otra es, ¿conserva el orden? ¿Qué quiere decir esto? Quiere decir.... |
| `p021` | `01:41:43 – 01:46:44` | 312 | valor y signo. Esta representación... expresa o sea, representa el número n... |
| `p022` | `01:46:44 – 01:51:40` | 461 | Y vamos a descubrirla cuando contestemos esta pregunta. ¿Cuántas representa... |
| `p023` | `01:51:45 – 01:56:38` | 293 | Es fácil. La razón es que es fácil la implementación. ¿Por qué? Porque si y... |
| `p024` | `01:56:51 – 02:01:53` | 440 | Cantidad de ceros, uno solo. ¿Conserva el orden? La respuesta es sí, conser... |
| `p025` | `02:01:55 – 02:06:55` | 435 | negativos. Entonces, esto me modifica de alguna forma lo que sería algo así... |
| `p026` | `02:06:55 – 02:10:10` | 335 | ¿Qué representación tendría? En principio positivo tendría representación 0... |

---
## 00:00:18 – 00:05:17

Bueno, esperemos que este fin de semana no haya borrado todo lo que vimos la vez pasada, porque tenemos que continuar con el mismo tema de códigos y errores. ¿Se acuerdan que el viernes estuvimos viendo el tema de que dado que las computadoras, en particular las computadoras binarias, que son las que de un tiempo a esta parte se utilizan, solamente reconocen, solamente son capaces de manipular en forma directa dos símbolos, el cero y el uno, todos los demás objetos que pretendamos manipular, procesar, transformar en una computadora va a tener necesariamente que ser representado mediante un sistema de codificación que asocie a cada uno de esos objetos un código binario que lo represente eso dijimos a veces por deformación del lenguaje se llama código binario tanto al sistema de codificación como a cada uno de los códigos particulares la combinación de 0 y 1 específica que representa a un objeto particular después vimos el problema de los errores el problema de que el mundo real donde discurre la computación o sea donde los sistemas informáticos los sistemas computacionales se implementan es un mundo físico ese mundo físico no es perfecto tiene errores y como tiene errores tenemos que ver cómo repercute eso en los sistemas de codificación vimos que si los sistemas de codificación no se diseñaban adecuadamente, la modificación de un bit como consecuencia de un error en la electrónica o en los medios físicos que se usan para almacenar o transmitir la información, podía generar la confusión de los objetos que estaban siendo representados y por tanto traer unos problemas.

O sea, la integridad de la información está fuertemente vinculada a la posibilidad de que el sistema de codificación sea tolerante o sea capaz de manejar los errores. Ahí definimos el tema de la distancia de un código para introducir, digamos, un poco la teoría sobre el aspecto. ¿Qué es la distancia de un código? Bien. Bien. Para todas las parejas posibles de código de un sistema de codificación, la distancia del sistema de codificación o distancia del código era la mínima de esas cantidades de bits que se necesitan para pasar de uno a otro.

Entonces dijimos, si el código tiene instancia 1, ¿es capaz de manejar errores? No, porque lo mínimo que puede fallar es un bit, y si alcanza que falle un bit para pasar de un objeto válido a otro válido, entonces el sistema de codificación no es tolerante a que falle nada, en definitiva. Entonces dijimos, bueno, para tener sistemas que sean capaces de manipular errores, tenemos que tener distancia como mínimo 2. Después vimos una fórmula general apuntando a vincular la distancia del sistema de codificación con la cantidad de bits que yo admitía que pueden fallar. Se acuerdan que siempre hay una hipótesis de trabajo, es decir, los sistemas si bien fallan, fallan de determinada manera en función de sus características constructivas o sus características particulares.

Entonces, en función de esa hipótesis de qué es lo que falla, o sea, cuántos bits pueden fallar, hay sistemas que se adaptan mejor o peor en función también de la distancia que tienen y en función también de cómo están construidos. La clase pasada, el viernes, avanzamos y vimos algunos sistemas de codificación, o algunos procedimientos en realidad, que lograban convertir un sistema de codificación que inicialmente tenía distancia 1 en sistemas de codificación que tuvieran otra distancia. Por ejemplo, vimos dos casos típicos, o dos casos emblemáticos, por decirlo así. ¿Cuáles fueron? La paridad. Ese sistema, ¿qué hace básicamente?

Convierte ¿qué en qué? Le agrega un bit. Bien. Pero, en definitiva, pasa de un sistema de distancia 1

## 00:05:19 – 00:10:22

a un sistema de distancia 2. Por lo tanto, es capaz de detectar el error de un bit. ¿Verdad? Porque distancia 2 es capaz de detectar el error de un bit. ¿Es capaz de corregir? No. Bien. ¿Cuál es el otro que vimos? Hamming. Códigos de Hamming. Bien.

Los códigos de Hamming también parten de un sistema de codificación con distancia 1 y lo convierten en un sistema de codificación con distancia 3. Por tanto, si suponemos que solamente falla un bit, ¿de qué es capaz ese código? Detectar y corregir. Y el otro día vimos entonces las expresiones, las fórmulas que Hamming diseñó para construir ese código. Después vemos también un ejemplo de un sistema de codificación que nativamente es un sistema de distancia 2. ¿Cuál era ese? ¿El? Más fuerte.

El 2D5. Perfecto. ¿Y qué representa el sistema de codificación 2D5? ¿Qué objetos representa? Se usa en código de barras, pero ¿qué son los objetos representados? Los dígitos decimales, del 0 al 9. Y tiene un código que, como su nombre lo indica, ¿cuántos bits tiene? 5. ¿Y cuál característica particular tiene ese código de 5 bits? Que siempre hay dos unos en cualquiera de los códigos posibles. Eso nos otorga la capacidad de tener distancia 2 y, por tanto, es capaz de detectar errores.

Dijimos que se usa en los códigos de barrio. Bien. Todo esto funciona como vimos en el tema de paridad y el tema de códigos de Hamming. Parten de la hipótesis, o mejor dicho, son aplicables. en aquellos escenarios donde la probabilidad de que falle un bit es baja y que la probabilidad de que fallen dos bits son sucesos estadísticamente independientes y por tanto la probabilidad es el producto, la probabilidad de falla de un bit por sí mismo sería el cuadrado de eso, y ese número es tan pequeño que se puede despreciar y por tanto, racionalmente asumir que lo que puede pasar es que falle un bit y uno asume que no fallan dos bits.

¿Se acuerdan que dijimos que eso es aplicable, por ejemplo, a qué tipo de sistemas? O a qué tipo de subsistemas, para ser más precisos. Memorias. Los bancos de memoria, que son sistemas electrónicos implementados en circuitos independientes, se adaptan especialmente a esa hipótesis de trabajo, con lo cual los códigos de Hamming o la paridad son apropiados para sistemas de bancos de memoria. Sin embargo, habíamos dicho que hay otros tipos de sistemas en los cuales esa hipótesis no se cumple. Y es más, se cumple casi la contraria.

¿Cuáles son esos sistemas? Los discos, los discos magnéticos o los discos ópticos, tipo DVDs o CDs, en los cuales justamente la probabilidad de que falle un bit al lado de otro que ya falló es alta por el mecanismo de grabación y por la forma en que pueden suceder los errores. Algo parecido sucede en las líneas de transmisión o en las redes. Bien, entonces para esos casos la solución de la paridad o la solución del código de Hamming no es muy efectiva. Porque en realidad la hipótesis de trabajo no se cumple. ¿Podría haber una adaptación de la paridad? ¿Se acuerda que vimos una forma de extender la paridad para que contemplara eventualmente eso?

¿Se acuerda por eso? Combinar paridad vertical con paridad horizontal, con paridad vertical, con lo cual tener un bloque de varios códigos y a su vez no solamente calcular para cada uno de los códigos el bit paridad, sino para todo el bloque en cada bit Digamos, en cada posición de bit calcular a su vez una paridad. Eso me da mejor tolerancia a las fallas de más de un bit. Pero luego hay otras técnicas. Hay dos técnicas más que son las más utilizadas para los discos duros o para la línea de transmisión. Una es la verificación de suma, se puede llamar. más conocida por su nombre en inglés, el checksum.

## 00:10:22 – 00:15:22

La verificación de suma o suma de verificación consiste en, dado un conjunto de códigos binarios que representan objetos en un sistema, cuando se los manipula en conjunto, por ejemplo, para almacenarlos todos juntos o para transmitirlos todos juntos, se agrega a ese bloque de información, se le agrega un código adicional, un código binario adicional, que se calcula como la suma binaria de los códigos binarios. O sea, se considera que los códigos binarios que voy a guardar, voy a transmitir, que son de m bits cada uno, Asumo por un momento, cosa que no es necesariamente cierta porque esos códigos lineales pueden estar representando cualquier cosa, pero asumo que son números.

Y los trato como tales y lo que hago es sumarlo. Hago una inmensa suma binaria. Y obtengo una suma, tendría acá eventualmente vistas adicionales porque en función de la cantidad de códigos podría darme un número más grande que... que la cantidad de bits del código, pues yo los descarto. Y me quedo algo así como la suma de los códigos y esto lo hago módulo 2 a la m, siendo m la cantidad de bits del código. A veces se usa 2M, o sea, el código, el checksum se implementa en dos veces el tamaño del código.

Eso depende, pero la idea es esa. Es hacer la suma y guardar o transmitir, además de los códigos, de la lista de códigos que yo considero, en ese bloque de información, la suma de ellos. Sí. Sí. No. Yo tengo, ponele que sean n códigos que voy a transmitir. Cada uno tiene m bits. Los sumo los n. Los n los sumo. Hago 1 más 1 más 0 más 1 más 1.

1. Me llevo lo que me dé. Y así hago la cuenta. ¿No? Esto eventualmente, esta suma de todo esto, te puede dar un número de más de m bits. ¿No? Los adicionales, los que están más significativos de los M, los quito. Esto es módulo 2 a la M. La suma de todos estos códigos, módulo 2 a la M. Bien. La teoría que está atrás de esto es... Que si cambian bits, varios bits seguidos, van a cambiar varios bits seguidos del mismo código o de dos códigos consecutivos o por el estilo.

Entonces, si bien una paridad calculada sobre esos bits podría dar lo mismo, la suma de todo esto se va a ver alterada porque, digamos, se va arrastrando los bits de error de una columna a otra. de la suma, ¿verdad? Entonces, el checksum o suma de verificación es una técnica básica bastante utilizada como mecanismo, digamos, mínimo de asegurar detección de errores cuando manipulo bloques de información. Fíjense en que solamente puedo detectar. Es imposible, mediante esta técnica, corregir, porque no voy a tener la menor idea de cuál B falló.

Sí. A ver, te dan la misma pero arrastrás para la otra. No, porque esto es suma binaria, o sea, es como si fueran números binarios. Si cambian dos bits en la misma columna, en la columna el número no va a cambiar, pero en la siguiente columna sí, porque vas a arrastrar un 1. Te vas a llevar 1, porque te va a dar 1 más 1 es 0, me llevo 1. Y ese 1 suma... Está bien, está bien. Si tenés esa situación, por eso es que el checksum es un mecanismo básico que

## 00:15:24 – 00:20:26

te asegura cambios normalmente en ráfaga. Quiere decir que cambian varios juntitos. Si te cambian salteados, ahí estás en un problema. Lo que pasa es que este tipo de sistemas se usan en ambientes donde el error probable sea en ráfaga. Y no un error, digamos, llamémosle salteado o algo por el estilo. ¿Ok? Bien, ¿se entiende? ¿Preguntas? Una versión, digamos, más elaborada de esta idea es lo que se llama...

Código de Redundancia Cíclica, más conocido como CRC. Los códigos de redundancia cíclica también están diseñados para proteger Un bloque de información. Y lo que buscan básicamente también es detectar errores. Genéricamente lo que hacen es detectar cambios. Por lo tanto, si detectan cambios, detectan errores. Y también son efectivos si los errores son en ráfaga. Si los errores son salteados, pierden la efectividad.

Por lo tanto, normalmente son aplicables en ambientes como las transmisiones, los discos duros, los discos ópticos, cualquier cosa que sea... manejado en forma serial, es decir, un bit atrás de otro. En eso es efectivo, en otros ambientes no. Bien. ¿A ustedes les suena el nombre de ese recén? Sí, ¿de dónde? ¿Perdón? Cuando se te rompe un disco. En realidad, cuando se te empieza a romper un disco, ¿no? Los discos normalmente comienzan a alertar sobre su situación de decadencia, por decirlo de alguna forma, y comienzan típicamente dando errores RC.

Y a medida que se va empeorando la situación, ese error de RC es más seguido hasta que un día no es error de RC y simplemente manda. Bien, ¿por qué? Bueno, porque los discos duros Típicamente protegen la información mediante códigos de ordenancia cíclica de forma tal que los bloques de información que guardan, que se llaman sectores en el caso de los discos, para cada sector se almacena también el CRC del sector. Y cuando el disco lee la información, recalcula el CRC, como vamos a ver ahora, y verifica que esté bien. Y por tanto, si está bien, da por buena la lectura. Y si está mal, da un error CRC.

Después, claro, varios reintentos y cosas por el estilo, que hace el disco por sí solo. Cuando no puede y sigue dando el error CRC, comunica al sistema operativo de que hay un problema. Y el sistema operativo nos indica a nosotros y ahí empieza el sufrimiento. O sea, porque es... Cuando uno tiene un error CRC, lo primero que tiene que hacer es salvar adecuadamente su información porque normalmente es un camino... A veces con un formateo se puede arreglar, pero normalmente es un camino sin retorno. Bien, ¿cómo es el tema de los CRCs? Bueno, lo que tiene de bueno el CRC es que le van a encontrar utilidad por primera vez y única vez en vuestras vidas.

a todo el sufrimiento que tuvieron en el liceo y en secundaria, donde supongo que habían estudiado polinomios, ¿verdad? Y siempre se habían preguntado, ¿para qué me va a servir esto? Todo de polinomios, encontrar las raíces, todo el estudio de la dinamética de polinomios, todo eso, ¿para qué? Bueno, hoy les voy a dar la buena noticia de que van a encontrar la justificación de todas esas horas perdidas. ¿Por qué? Porque el cálculo SRC se basa en la aritmética de polinomios. ¿Y consiste en qué? Consiste en decir, bueno, yo en realidad tengo que transmitir un mensaje, un cierto código binario o un conjunto de códigos binarios que en definitiva va a ser una chorrera de unos ceros...

## 00:20:31 – 00:25:29

Y así, ¿no? Va a haber un cierto conjunto de, llamémosle, M bits a transmitir en total. Ese conjunto de M bits puede ser, por ejemplo, como en el caso de los discos, son... Típicamente 512 bytes. Es decir, cada byte ocupa 8 bits. Estamos hablando de 4096 bits por cada sector. Son 4096 0s y 1s como chorreras, así como una serie.

Yo pude imaginar que en realidad esta lista de 0s y 1s Pueden imaginar por un momento que en realidad son los coeficientes de un cierto polinomio binario de grado M-1. Ese polinomio lo voy a llamar MDX. ¿MDX qué es? Es este por X a la M-1 más este por X a la M-2, así desde sí, hasta este por X más este. son los coeficientes de un polinomio. Es algo que en principio nadie podría poner en cuestión, este lo puede hacer, es una interpretación.

¿Ok? Bien, luego voy a considerar otro polinomio que voy a llamar polinomio generador o G de X, que es de grado R. ¿Ok? Ese polinomio generador que hago R también va a ser una colección de ceros y unos que serán los coeficientes de ese polinomio. Ese polinomio se llama G. ¿Ok? Bien. ¿Qué hago entonces? Lo que hago es considerar el polinomio... x a la r por m de x.

Este polinomio lo llamo... Bueno, todavía no lo llamo nada. Considero este polinomio. El polinomio x a la r por m de x. Y x a la r por m de x lo voy a dividir entre g de x. ¿Ok? Agarré el polinomio de X, ¿se acuerdan? Aquel que tenía los coeficientes coincidían con los bits del mensaje que quiero transmitir o escribir o guardar, lo que sea. Lo multiplico por lo que dice la R, o sea, le subo en R el orden y lo divido por ese polinomio G de X, que por ahora es un polinomio dado, es algo que se me ocurrió considerar.

Y bueno... Esto me da un cierto polinomio cociente más un cierto polinomio resto. Esto siempre lo puedo hacer. Y esta expresión es la división entera de polinomios hecha con el mecanismo que ustedes en su momento estudiaron. No presenta ningún problema. ninguna cosa rara simplemente por ahora hay algo de mágico en todo esto estoy hablando de polinomios, elevando el orden y dividiendo pero la gracia de esto es que yo voy a considerar un polinomio T que va a ser x a la r m Más R de X.

Si quieren para verlo más claro vamos a hacerlo por menos. Y después les digo un detalle. Yo consigo T de X. El polinomio formado por X a la RM de X menos R de X. Pregunta. ¿Qué propiedad particular o destacable tiene el polinomio T de X?

## 00:25:32 – 00:30:33

Es divisible entre G de X, efectivamente. Bueno, entonces lo que hago es, en vez de enviar o de transmitir o de almacenar M de X, lo que hago es transmitir o almacenar T de X. TDX es el que transmito. Y cuando al otro lado de la línea de transmisión, o cuando hago la lectura para recuperar o almacenar un disco, lo que sea, leo TDX, la forma de verificar que no hubo errores, cuál va a ser, o cuál imaginan que va a ser. digamos, ver si sigue siendo divisible por g de x. Fíjense que cualquier bit que haya cambiado, lo que va a generar es que no sea divisible y por tanto voy a poder detectar la situación de error.

Se puede demostrar, en la teoría de S.R.C. Asirio indica, no vamos a hacer nada que se le parezca, no se asusten, se puede demostrar que Si el polinomio G de X está adecuadamente elegido, por ejemplo, tiene el término independiente y tiene algunas otras características que los investigadores han estudiado, se puede demostrar que se pueden detectar hasta R bits cerrados en ráfaga. O sea, hasta R bits consecutivos cerrados, este sistema lo detecta. También, igual que decíamos hoy, el sistema no es muy robusto si los errores son salteados. O sea, si no son en ráfaga, la cosa se complica un poco. Pero igual puede detectar.

Pero hasta R bits en ráfaga te los detecta. Hasta una ráfaga de R bits te lo detecta. Bien. Ahora, ustedes dirán, Y yo para hacer esto tengo que hacer la división del polinomio y hacer un programa que divida el polinomio y todo eso. Podría ser una alternativa. Pero cuando yo les digo, esto se tiene que implementar en hardware, en tiempo real, ¿qué quiere decir? Que no puedo perder tiempo cuando estoy transmitiendo o grabando en hacer todos estos cálculos. Ustedes dirían...

¿Y cómo resolvemos el entuerto este? Bueno, se resuelve porque la aritmética de polinomios binarios tiene alguna característica interesante. Se resuelve en forma muy sencilla, en forma iterativa, agregando el siguiente bit, o sea... Considerando siempre una ventana de R bits y moviendo de a uno, haciendo una cuenta que es una cuenta, digamos, que es una operación lógica sobre esos R bits y moviendo de a uno. O sea que yo, a medida que los bits los voy transmitiendo, los voy grabando, puedo ir calculando el CRC con un algoritmo muy sencillo de implementar en hardware. Esto es porque es binario.

Si fuera decimal, estamos hablando de otra cosa, ¿no? Pero al ser binario, la operación, se convierte en operaciones muy sencillas que se pueden hacer en forma de bucle mediante operaciones unitarias básicas. Eso me permite que esto se implemente por hardware fácilmente. Y la otra propiedad interesante es que por la forma que yo construí TDX, en realidad, a los efectos de lo que aquí iba a ser, Restar R de X o sumarlo es lo mismo. Y lo otro interesante, a los efectos de aritmética, digamos, de polinomios que yo quiero usar, fíjense en lo siguiente. R de X, ¿qué grado tiene?

¿Qué? Menor que G de X. Por lo tanto, si estos... A ver, r de x, los coeficientes de la parte que aporta r de x, ¿afectan a los coeficientes de esta parte?

## 00:30:42 – 00:35:40

No, ¿por qué? Porque aquí, digamos, el término de menudo orden, ¿cuánto vale? es x a la r. Y este no tiene ningún término x a la r. Por tanto, si yo escribo este polinomio, escribo solamente los coeficientes que voy a tener. Voy a tener los m bits del mensaje original. ¿Y luego qué? Y después tendré r, como máximo r bits de que le agrega el R. Este R es el CRC.

A eso se le llama CRC. Es el resto. Lo interesante de ese algoritmo, que les dije que se va haciendo, es que automáticamente me genera esos R bits al final. Y ya salen atrás de los bits del mensaje. Pero lo más interesante aún es que si todo ocurrió bien y yo aplico ese mismo algoritmo sobre los m más r bits que transmití conjunto, el resultado tiene que dar 0. Es otra propiedad que se puede ver si hacen las cuentas. Entonces... Algo que parece muy complicado de implementar y que en principio da lugar a programas y cosas raras, se implementa en hardware directo.

Muy fácil. Y es como quien dice un algoritmo reversible. O sea, lo aplico dos veces y me da cero. Si sobre el resultado del algoritmo lo aplico de vuelta al mismo algoritmo, me resulta cero al final. Y eso es... Otra ventaja que tiene para la parte de verificación. O sea, verificar que funciona bien es sencillo. ¿OK? Bueno. ¿Preguntas de esto? Sí.

Más significativos, exacto. Y esa es la otra ventaja que tiene, que capaz que no quedó explícitamente clara. Es, ¿cómo recupero el mensaje? Fácil. Quito los últimos R. Listo. Los M más significativos son el mensaje. O sea, la forma en que armé las cosas, el mensaje fue igual. Le agregué al final un código. Por ejemplo, esta técnica también se usa en la firma electrónica. Es muy común que para firmar se haga una técnica parecida a esta donde G de X es la firma.

Y entonces, este polinomio solamente es conocido, la clave es conocida por las puntas. Y entonces ya saben que está firmada por mí, porque yo soy el dueño de ese G de X. O sea, se puede usar para varias cosas. En particular, los G de X son conocidos, ¿no? O sea, hay G de X estudiados para de 16 bits, de 32 bits, de 64 bits, en función de cuál sea la cantidad de bits que quiero que tenga el CRC. ¿Preguntas? Sí. Sí, es referencia a la cantidad de bits, básicamente, que tiene el GDX. ¿Perdón?

No, si todo es el dragón, no podés. O sea, la capacidad de detección está en función de la cantidad de bits que tiene el polinomio g de x, los coeficientes de g de x. Por eso es que hay CRCs de 32, de 16, porque eso te determina. El g de x te determina el tamaño del resto. Con lo cual... te va a determinar la capacidad de corrección incluso algunos GDX bien elegidos pueden en unos casos hasta R más 1 R2 simultáneo pero nunca más de eso lo otro que hay que tener claro es que si falla un bit al principio y un bit por el medio y otro al final por más que sean menos que R no está asegurado Porque no son en rafag.

Esto... No, no, no hay relación.

## 00:35:43 – 00:40:42

No, por ejemplo, para mensajes de 4.096 bits, como son los sectores de disco, se usa típicamente de 16 a 32. O sea, claramente, la probabilidad de que una... El problema que hay es un poquito distinto. La probabilidad de que un error físico produzca una ráfaga de errores mayores a R depende de M, ¿no? De alguna forma. Cuanto más grande es M, más posibilidades tenés de que ocurran o errores en ráfaga o más de un error en ráfaga que ahí ya caes en... Entonces, desde el punto de vista del diseño, sí hay una relación entre R y M. No puede ser M, no sé, cualquiera, ¿no?

Porque ahí entras al problema de La hipótesis de trabajo de que hay hasta R bits en ráfaga entra a flaquear. Y ahí tenés problemas con el sistema. Y normalmente se usa esto, se usa, por ejemplo, típicamente en discos. Los sectores son de 512 bytes, típicamente. Y usan SRCs de 16 o de 32 bits. Sí. Sí. Sí. El orden de g de x tiene que ser menor que m. El orden de g de x tiene que ser menor que m. Yo dije que el orden de g de x es r.

Es r. Y entonces uso x a la r, m de x. Perdón. ¿Cuál? A ver. Si el orden de x de r de x, ¿cuánto puede ser máximo? r menos 1, ¿no? Porque es el resto. Y esto, el que tiene menos se tiene x a la r, con lo cual no hay forma que te peguen. ¿Sí? ¿Sí? Bien, el generador se propone y normalmente lo que ha sucedido es que los fabricantes, investigadores, universidades han propuesto GDX.

Por ejemplo, hay algunos GDX que están normalizados por la Unión Internacional de Telecomunicaciones para usarse en transmisiones. Hay algunos que fueron propuestas de IBM en su momento. En general lo que sucede es que algún grupo de investigadores analiza un GDX particular demuestra propiedades en forma estadística y, bueno, después se presenta en algún congreso y es adoptado por la industria. Lo que pasa acá es que tiene que ser un estándar, tiene que ser algo que todo el mundo acepte porque claramente los dos extremos del tema, por ejemplo, el sistema que lee de un disco y el que graba en el disco, que pueden ser de fabricantes distintos, tienen que coincidir en el SRC que usan.

Lo mismo en línea de transmisión. Bien, ¿preguntas? Bueno, ¿se acuerdan que toda esta historia de los sistemas de codificación venían a cuento de qué? ¿Qué tema estábamos recorriendo? ¿Ya se olvidaron? ¿Por qué teníamos que codificar? Bien, y entonces dijimos que íbamos a trabajar con representaciones. ¿Se acuerdan que este es el tema básicamente de representación interna de datos?

Entonces, ahora... De aquí en adelante... Vamos a olvidarnos del tema de los errores. Ya sabemos cómo podemos proteger un sistema de codificación de distancia 1 y agregarle capacidad de manejar errores. Eso ya lo vimos. O con código de Hamming, o con paridad, con CRC, con Chexum, con lo que sea.

## 00:40:43 – 00:45:48

Ahora nos vamos a preocupar solamente de los sistemas de codificación sin capacidad de manejo de errores. Por lo tanto, posiblemente todos los sistemas de presentación que vamos a ver ahora van a ser de distancia 1. Pero eso no nos preocupa. ¿Por qué? Porque ya sabemos cómo se puede construir uno que sí maneja errores a partir de uno que no maneja. Y para no complicarla más, vamos a separar los temas. Lo que vamos a estudiar ahora son las formas, distintas formas, que los sistemas de computación tienen para representar los tipos de datos más habituales en los sistemas.

Entonces vamos a ver cómo se representan, por ejemplo, los caracteres, cómo se representan los números, qué son los elementos, los tipos de datos básicos, elementales, que todo lenguaje de programación soporta y que por tanto todo sistema debe de alguna forma manejar. Vamos a empezar con uno posiblemente simple. Va simple porque... No tan simple. Vamos a ver. Tipo, carácter.

O sea, una de las cosas... que necesitamos manejar en las computadoras son letras. En fin, son textos. Yo tengo que manejar textos. Tengo que poder escribir cartas o almacenar textos, manipularlos, editarlos. Los textos se conforman de caracteres, de signos de puntuación, de dígitos. También, dentro de los caracteres se incluyen, y dentro de los sistemas de codificación de caracteres, se incluyen habitualmente un conjunto de caracteres llamados caracteres especiales, que tienen como objetivo controlar algunos aspectos del, por ejemplo, la impresión cuando yo mando a una impresora, Además de los caracteres que le mando para que los imprima, los dibuje, digamos, sobre el papel, también le voy a mandar ciertas órdenes, como por ejemplo, que salte de hoja, cambie de hoja, o que cambie de línea, que vaya al principio de la línea, y ese tipo de cosas, que son órdenes que también tengo que enviarle a la impresora y que de alguna forma...

la historia hizo que se codificaran también dentro del sistema de codificación de caracteres. O sea, que un sistema de codificación de caracteres incluye letras mayúsculas, letras minúsculas, dígitos, signos de puntuación, signos especiales, por ejemplo, el signo de la moneda, y además caracteres especiales, que son caracteres de control para... los dispositivos de despliegue, por ejemplo pantallas o impresoras. La historia de los sistemas de codificación de caracteres indica que hasta mediados de los años 70, Cada fabricante de computadoras tenía su sistema de codificación de caracteres. Ya a fines de los 60, y empezó después a popularizarse en la década de 70, se vio una necesidad en la industria que fue la de compatibilizar las representaciones de los caracteres.

¿Por qué? Bueno, porque había nacido... la necesidad de interconectar los sistemas, interconectar las computadoras. Piensen ustedes que ya a fines de los 60, principios de los 70, nace la ARPANET, la

## 00:45:48 – 00:50:51

actual Internet, que era en ese momento una red bastante básica de interconexión de computadoras del Departamento de Defensa de Estados Unidos y algunas universidades. O sea, el ejército de la Armada de Estados Unidos y algunas universidades. que no necesariamente tenían todos computadoras del mismo fabricante. Por lo cual, el problema de que cada fabricante tenía su propio sistema de codificación representaba una dificultad al momento de intercambiar información entre sistemas. También estaba el tema de, bueno, si yo, no sé, por ejemplo... migro de una empresa a otra, compro una computadora de otra compañía, bueno, tenía que haber una forma de migrar la información sin tener que retipiarla nuevamente, introducirla nuevamente desde cero.

Y por eso es que apareció en ese entonces el primer sistema de codificación, uno de los primeros sistemas de codificación estándar, que se llamó Se pronuncia ASCII, se escribe con una sigla que es A-S-C-I-I. Esta sigla significa American Standard Code Information Interchange. Es decir, un sistema de codificación de información o para intercambio de información americano.

Esto fue diseñado por una entidad de Estados Unidos que se dedica a hacer estándares en Estados Unidos. El estándar lo que hizo fue codificar usando 7 bits. O sea, el código tiene 7 bits, quiere decir que son Cada código binario que representa un carácter es de 7 bits. Naturalmente, desde hace un tiempo, ya desde los décadas de 70, las computadoras dejaron de tener un número de bits, digamos, ¿cómo decir? Cada fabricante le ponía el número de bits que quería. Algunas computadoras eran de 6, otras de 8, otras de 12.

El tamaño, digamos, de la palabra en la computadora. Y en general se popularizó las computadoras cuyo tamaño de palabra corresponden a múltiplo de bytes, ¿no? O sea, un múltiplo de 8. 8, 16, 32. 24 en general no hubo. Entonces, en realidad, el código ASCII, el código, por más que es un código de 7 bits, normalmente se guardó, se almacenó, se transmitió en un contenedor de bytes, o sea, en un contenedor de 8 bits, simplemente colocando el octavo bit en cero.

Entonces, el bit más significativo estaba en cero y los últimos, los 7 bits menos significativos, eran el código. ¿Cómo se especificaba el código ASCII? ¿Cómo se especifica en general un sistema de codificación de caracteres? Bueno, tiene una tabla. una tabla donde aquí vamos a ver porque yo estoy escribiendo esto así acá la fila se pone así Ustedes dirán, pero no estamos hablando de un código binario. Y lo que estoy escribiendo, ¿qué son? Hexadecimal, dígitos hexadecimales. ¿Por qué imaginan ustedes que estoy escribiendo dígitos hexadecimales cuando

## 00:50:51 – 00:55:49

estoy hablando de un código binario? Por simplicidad. En realidad, lo que yo tenía que haber escrito, en verdad, es... Aquí tiene que haber puesto 000, acá 001, acá 010 y así acá 0000 hasta 1111. ¿Por qué imaginan ustedes que los de arriba son de 3 bits, las columnas son de 3 bits y las filas son de 4 bits? Exacto, porque entre las dos suman 7 bits. Entonces, en realidad lo que hay aquí, la forma de codificar es, en las columnas codifico los bits más significativos del código binario y en las filas pongo los bits menos significativos del código binario.

Entonces, por ejemplo, acá, en la columna correspondiente al 1 0 0, que es el 4 en hexa, Y este de acá, la fila correspondiente al 00001, está esta letra. Acá está esta, acá está esta. Por ejemplo, acá está esta letra. Acá está esta, acá está esta y así. Acá, por ejemplo, está esta. Acá, Está esto. ¿Qué es esto?

El cero. Es el carácter cero. No es el número cero. Fíjense en que el carácter cero, ¿qué código binario tiene en la representación ASCII de caracteres? No escucho todavía. El carácter 0, ¿cuál es el código binario de ASCII? 0110000. ¿Cuál es el carácter 9? ¿Cuál es el código binario del carácter 9? ¿Qué?

¿Qué? 0, 1, 1, 1, 0, 0, 1. Supongo que el fin de semana ya se aprendieron de memoria los códigos binarios de 4 bits correspondientes a los dígitos, ¿no? De X decimales. Bien, ¿cuál es el código binario de la B minúscula? No es tan difícil mirar la tabla. ¿Verdad? 1, 1, 0. 0, 0. 1, 0. ¿Cómo se hace?

Fácil, ¿no? Yo ubico el carácter en la tabla. Los 3 bits más significativos del código están en la columna. Los 4 bits menos significativos están en la fila. Ya está. Sencillo. Bueno, el código ASCII ustedes tienen en las notas, tienen toda la tabla con todas las cosas. Acá, en estas dos secciones, son caracteres de control y en la del 2 tienen caracteres de puntuación y algunos especiales.

## 00:55:56 – 01:00:58

O sea, los 32 primeros códigos binarios del código ASCII, los que corresponden a las dos primeras columnas de la tabla, son caracteres llamados de control. ¿Qué significa? Que son caracteres que están pensados para manejar la comunicación con los periféricos que tienen que mostrar el resto de caracteres. Los más destacables. El código binario 0001101, que habitualmente en vez de escribirlo así, lo voy a escribir en hexadecimal, que es más fácil. ¿Cuál es el hexadecimal de esto? ¿Cero?

Ya veo que no estudiaron. ¿Cero cuánto? 1, 1, 0, 1. ¿Qué es? ¿La? D. Este es lo que se llama CR o Carriage Returns. Retorno de car. Y después este. 0, 0, 0. 1, 0, 1, 0. Que esto en hexadecimal, ¿qué es? 0, X.

0. 1, 0, 1, 0. A. Este se llama line feed. O... Avance de línea o alimentación de línea. El carriage return, ¿qué es lo que hace? Vuelve al principio de la línea. Y el line feed, ¿qué hace? Avanza a la línea siguiente, hacia abajo. Ahora, ¿qué nombres raros, no? En particular, el carriage return.

Retorno de carro. traducción literal. ¿Alguien sabe por qué se llama Carriage Return? Sí. Automáticas. No, justamente no. Las mecánicas. Las viejas máquinas de escribir, ¿no? Las viejas máquinas de escribir tenían un teclado donde cada vez que uno apretaba una tecla disparaba Un martillito con la letra en metal que pegaba sobre la cinta entintada y eso pegaba en el papel.

Ahora, esa letra era fija. Entonces, para poder escribir en una línea, movían el papel con el carro. Hay un carro que transportaba el papel y se iba moviendo. Entonces uno iba escribiendo y el carro avanzaba hacia la izquierda de uno. Cuando el carro llegaba al tope, tenía una palanquita. Primero sonaba la campanita para alertarte que estaba llegando al fin del carro. Y entonces tenía una palanquita que uno le pegaba así y lo que hacía era llevaba el carro hasta el principio de la línea y a su vez esa palanquita así le pegaba con más fuerza, hacía clic y el rodillo que alimentaba, que digamos que soportaba el papel, hacía un paso.

Tenía un rodillito que el rodillo, el papel pasaba adosado al rodillo, entonces cuando yo le pegaba a esa palanquita, clic, avanzaba un paso y eso era una línea. Con lo cual, normalmente yo hacía avance de línea y retorno de carro para continuar escribiendo al comienzo de la siguiente línea. Cuando se construyeron las primeras máquinas telex y las primeras máquinas de impresión, copiaron esta idea Ya en forma mecánica, más automática, ¿no? Pero más o menos respetaron esto.

Ya no se movía el carro, se movía la cabeza de impresión.

## 01:00:59 – 01:06:03

Empezaron a hacer una bolita que giraba y pegaba. Después hicieron cosas más elaboradas. Pero quedó el Carriage Return y el Line Feed como herencia de las máquinas de escribir de la primera época, de principios del siglo XX. Bien, entonces... Esto es el ASCII. ¿Qué pasó? El ASCII rápidamente se encontró con un problema. Y el problema se puede decir que está en la primera letra de su sigla. El problema que tenía el ASCII es que era American. Y era demasiado American.

¿Qué significaba esto? Que lo que codificaba era el alfabeto inglés de Norteamérica, los símbolos especiales que se usan en inglés de Norteamérica, los caracteres de puntuación, todo de lo que era Norteamérica. Entonces, por ejemplo, el ASCII, el ASCII original de 7 bits, no tiene la letra Ñ. No tiene la letra, por ejemplo, la cerilla, la que se usa en portugués, la C con la colita abajo. No tiene ninguno de los símbolos que usan lenguajes... como el alemán, ni hablar del griego.

Pero no solamente eso, sino que, por ejemplo, tampoco servía para Inglaterra, porque el signo de moneda que usaba era el pesos, que es el signo del dólar, pero no usaba el signo de la libra esterlina, que es el que usan en Inglaterra. O sea que el American era realmente American. Un sistema aplicable a... el intercambio de información entre sistemas computacionales americanos. Pero no tenía, en principio, en el diseño original, un alcance internacional. Cuando la necesidad de intercambiar información pasó de ser un problema solamente de Estados Unidos a ser un problema internacional, surgieron iniciativas para diseñar sistemas de codificación que fueran internacionales, o sea, que se adaptaran a un amplio abanico de lenguajes, de países, de usos, de signos de puntuación y de caracteres especiales de estos países.

Ahí hubo básicamente dos intentos rápidamente, o sea, casi en simultáneo, salió el ASCII, se ve la necesidad de expandirlo internacional y hubo dos intentos. El que llamo, podemos llamar, yo lo llamo, digamos, en familia lo llamo Velázquez Epson, porque en realidad fue el fabricante de impresoras Epson que lo implementó y lo popularizó como tal. Es un ASCII diseñado por la misma organización de estándares americano que hizo el ASCII original. Pero bueno, digamos, se popularizó en los manuales de Epson, que era un fabricante de impresoras japonés que tenía vocación internacional y por lo tanto encontró una solución a esto usando ese diseño de...

que es básicamente mantener los 7 bits, pero elegir 10 caracteres, típicamente 10 caracteres especiales y de puntuación, y cambiarlos en función del país en el cual se estuviera. Por ejemplo, lo que... En el ASCII americano, el código binario que representaba a la barra. En el ASCII español, o sea, el ASCII que no es inglés, sino el ASCII español, era la N. Entonces, por ejemplo, las impresoras tenían adentro un conjunto de llavecitas

## 01:06:03 – 01:11:04

que uno las combinaba... para configurarla. Le empezó diciéndole, bueno, ahora te voy a mandar ASCII en español, te voy a mandar ASCII inglés, te voy a mandar ASCII UK, del Reino Unido, te voy a mandar ASCII francés, te voy a mandar ASCII portugués. Y en función de qué ASCII elegía, me cambiaban esos caracteres especiales y esos caracteres de puntuación. Bueno. Lo que pasaba cuando empezó a popularizarse el mundo del PC en esa época, por ejemplo, es que yo mandaba a la impresora un listado de directorio, que se hacía en DOS en ese momento, ¿no?

En el principio de la década de 80. Entonces, el DOS me decía, el directorio de C dos puntos barra, Talcosa es esto. Salía precioso. El directorio de C2.señe es talcosa. Porque claramente habían elegido la barra inclinada, que casualmente Microsoft también eligió para indicar el path, el camino hacia los archivos, hacia las carpetas.

Y entonces aparecía como ñ en la impresora. Muy lindo. Bueno, si bien esta fue una solución, no fue una solución muy elegante porque tenía todos estos problemas. O sea, tenía que estar cambiando la impresión en función de lo que mandaba, los caracteres, en definitiva, me quedaba sin algunos caracteres. Tenía que sacrificar determinados caracteres que estaban en inglés para que aceptaran otros que estaban en español. Y no siempre eso quedaba bien resuelto. Entonces, en realidad, lo que pasó fue que IBM cuando diseña el PC hizo una versión propia, la que podríamos llamar IBM PC, que después la estandarizó.

Después tiene un nombre estándar, pero originalmente fue un diseño de IBM que lo hizo para el primer PC y lo que hizo fue extender el código ASCII a 8 bits. ¿Cómo lo hizo? Lo hizo manteniendo los primeros 128 códigos, o sea, los que corresponden a el bit más significativo en 0, estamos hablando de estas columnas que están acá, son el mismo que el ASCII inglés original, que el ASCII americano original.

Y lo que hizo fue, acá siguió, 8, 9, hasta el F. Y en estas columnas agregó... la Ñ mayúscula, la Ñ minúscula, la cerilla, esa que es una especie de beta que usan en el alemán, las letras acentuadas, por ejemplo, la E acentuada, todas las vocales acentuadas del idioma español, las vocales con diéresis o con el acento francés, que es al revés, o sea, todas esas cosas que no estaban en el ASCII americano, las agregó todas por aquí. Como todavía les sobraba en algunos lugares, y teniendo en cuenta, recuerden, el primer PC que salió no tenía gráficos. Era solamente de caracteres.

Entonces, la presentación era un poquito, ¿cómo decirlo?, tosca. ¿Qué se le ocurrió a los diseñadores de IBM? Ah, vamos a poner caracteres gráficos. Entonces crearon caracteres, por ejemplo, que eran un ángulo, una raya, eran así, que les permitía hacer recuadros, hacer tablas y mostrarlas en forma continua. Entonces varios de los códigos binarios que usa el set de caracteres IBM PC, se refieren a caracteres gráficos que estaban pensados para ser, básicamente, ser usados con el monitor, o sea, con la pantalla, para poder verlos y quedar bonito, y quedar más o menos lindo,

## 01:11:04 – 01:16:06

¿no? Tener algo recuadrado, tener tablas o cosas por el estilo. ¿Se entiende cuál fue la idea de IBM? ¿Sí? Bien. Ahora luego... Lo que pasó fue que en realidad esta propuesta de IBM era un diseño específico para el PC que algunos fabricantes de impresoras terminaron adoptando y las impresoras también tenían ese conjunto gráfico y todo lo demás y funcionaban en forma ajustadas a la computadora.

Dejó de pasar de que yo mandara a imprimir una cosa y aparecía otra. Sino que justamente cuando yo configuraba la impresora para que soportara el juego de caracteres PC de IBM, entonces lo que aparecía en la pantalla era lo mismo que aparecía en la impresora. Pero el problema era que eso era una propuesta de un fabricante que estaba muy orientado a su necesidad concreta de manejar caracteres gráficos, pero dejaba afuera todavía algunos lenguajes, algunas caracteres requeridos en algunos de los idiomas occidentales. Con lo cual, lo que sucedió fue que la ISO, que es la International Standard Organization, o sea, la Organización de Estándares Internacionales, que es una dependencia, está vinculada a Naciones Unidas, es una organización multinacional que tiene por objetivo establecer estándares aplicables en todos los países.

Por ejemplo, se dedica a cosas tan variadas como el pase de los tornillos hasta el tamaño de las hojas. Ustedes conocen las hojas A4, A3, A2, A1, A0, S. Los formatos A son ISO, son de esta organización de estándares. Bueno, entre las cosas que diseñó fue, encaró el diseño de sistemas de codificación de caracteres. Y ahí, a partir un poco de las ideas que usó IBM de extender el ASCII, Diseñó el 8159, nunca me acuerdo el número de cuál es. Es el 8859. Él hizo 8859-1.

En realidad lo que hizo fue diseñar varios conjuntos de... sistemas de codificación de caracteres de 8 bits que se adaptaran a distintas regiones del mundo en materia de lenguajes el 8859-1 es para digamos los idiomas llamémosle occidentales de tipo latino por decirlo de alguna forma eso incluye a todos los lenguajes de Europa occidental y de América. ¿Cómo es el 8859? Bueno, la misma idea. Los 7 bits menos significado...

Los 128 códigos primeros, o sea, las 8 primeras columnas de la tabla, coinciden con el ASCII americano. Y las siguientes 8 columnas es decir, aquellas que corresponden al bit más significativo en uno, son los caracteres correspondientes a los distintos lenguajes y demás. La diferencia es que con el MPC no tiene caracteres gráficos y por tanto usa todos esos códigos libres para agregarle más lenguajes. El problema que tiene el sistema de codificación 88-59-1, es que no usa códigos compatibles con el IBM PC.

## 01:16:08 – 01:21:11

Entonces, lo que pasó es que los fabricantes de impresoras, en particular las impresoras láser que empezaron a aparecer en la década del 80 y demás, comenzaron a usar el 88-59. Windows, cuando salió, comenzó a usar 88-59. Pero el DOS, que todavía seguía conviviendo con los sistemas Windows en la década de 80, seguía usando el IMPC. Con lo cual, cuando se mandaba un texto a la impresora, volvía a padecer problemas de compatibilidad. Si se mandaba DOS y la impresora estaba en 88 o 59, funcionaba mal. Pero si se mandaba de Windows, funcionaba bien. Y si la impresora se confundía, va para otra forma. Entonces había como una especie de incompatibilidad entre las impresoras y los textos o lo que se manda a imprimir desde los sistemas operativos.

Bien, además de este ISO 8859, después Lo que intentó, digamos, como decíamos, ISO sigue siendo un código de 8 bits. Por lo tanto, es capaz de representar 256 símbolos distintos. O sea, 256 caracteres de algún tipo. Eso es apto para manejar muchos lenguajes que se usan en muchos países del mundo. Pero no todos. Por ejemplo, ¿cuáles no son capaces de manejar un código de esas características? El árabe, depende de cuál árabe sea. Podés llegar.

Sí, los que son del lejano oriente, las lenguas escritas de Japón, de China... No todas, pero hay muchas que usan mucho más que 256 caracteres. Incluso hay lenguas que escritas usan directamente ideogramas, o sea que es prácticamente imposible. Estamos hablando de miles de ideogramas distintos. Entonces, este sistema no se adapta correctamente a manipular esos caracteres. esos lenguajes, esas lenguas, esos sistemas de escritura. Tanto la ISO creó un sistema de 16 bits y a su vez también existió una iniciativa que dio origen a la familia UTF. UTF fue una especie de consorcio de empresas entre las que estuvo Apple, Hewlett Packard y algunas otras, que intentó generar un sistema de codificación estándar para cualquier cosa.

Tanto lenguas escritas en, digamos, tipo caracteres, tipo caracteres que no fueran, que fueran más de 256 caracteres, tipo ideogramas, inclusive... Cosas como, por ejemplo, la notación matemática, la notación química. O sea, fue un proyecto muy ambicioso. De eso quedó algunas cosas que se usan en el día de hoy. Y, por ejemplo, están los que son guión 8 o guión 16. Y eso dice la cantidad de bits que usa. Es otro sistema de codificación más que es paralelo al que hizo la ISO, valga la redundancia. que usa también de vuelta cosas parecidas al ASCII extendidos y como suele suceder, no siempre son compatibles.

Hoy por hoy conviven en el mundo los sistemas de tipo ISO 8859 o ISO 88 algo con los UTF-1. Y de hecho, algunos de los problemas que ustedes posiblemente se encuentren al leer mensajes o al leer correo electrónico, cosas por el estilo, es que muchas veces van a ver que las letras acentuadas aparecen raras, aparecen símbolos extraños. Y eso es porque el lenguaje original en el cual fue codificado es uno de estos y el código, digamos, el sistema de codificación de caracteres que están

## 01:21:11 – 01:26:11

usando en el lector es otro. Entonces, como no se entienden y no siempre la detección automática que tienen algunos lectores funciona, entonces no son capaces de darse cuenta en qué está codificado y lo muestran mal. Eso aparece porque se usan más sistemas de codificación. O sea, se usa más de un sistema de codificación y genera esa problemática. ¿Cómo se arregla? Bueno, hay que ir y seleccionar a mano el código... el sistema de codificación de caracteres y ahí se ve bien. Lo cual, digamos, siempre y cuando, por supuesto, el lector que estén usando acepte seleccionar a mano el sistema de codificación, no todo el vaso. ¿Ok?

Bueno, entonces, esto es el tipo carácter. Vamos a ver ahora el tipo string o cadena de caracteres. Básicamente podemos considerar que hay dos maneras de representar las cadenas de caracteres. Una es lo que podríamos llamar con un récord. O la que muchas veces se llama ASCII Z. Porque originalmente se llamó ASCII Z y ahora podría llamarse terminación en nulo.

Cuando es con un récord, la representación de la cadena es un registro que tiene dos elementos. Uno es el largo de la cadena y el otro es la cadena de caracteres uno atrás de otro, representados en algún sistema de codificación de caracteres. La variante ASCII Z no usa un registro, usa directamente la cadena de caracteres codificados en algún sistema. Bueno, nació en ASCII, pero se puede usar cualquier otro. ¿Y cómo se termina la cadena? Bueno, se usa un carácter especial que se reserva para marcar el fin de la cadena y que por tanto no se puede usar en la cadena.

Ese carácter es el que tiene como código el 00, que es el llamado carácter nulo. Entonces, un string representado en formato aquí Z va a estar representado por los caracteres de las letras que yo quiero escribir en ese texto. Y cuando termina, le coloco un carácter nulo. ¿Se entiende? ¿Sí? Veamos. ¿Cómo sería el código binario de ese string?

O sea, quiero encontrar el código binario que representa este string usando ASCII Z. Soy todo Dios.

## 01:26:30 – 01:31:22

De a uno, por favor, que no se atropellen. ¿Cómo es que acabamos de explicar se representa un string mediante el sistema de codificación ASCII Z? ¿Perdón? Bien. OK. Tengo que colocar los códigos binarios correspondientes al ASCII de cada una de esas tres letras y después colocar el null. Bueno, vamos a hacerlo. ¿Cuál es el código binario de la C? ¿Cero? No.

Eso que me acabas de decir es el dígito 2. En hexa decímelo, así después lo pasamos. ¿Cuántos en hexa? Cuatro o tres. O sea que... Vamos a escribir en 8 bits porque normalmente se guarda en 8 bits. Entonces es 01000011. Eso es la C. 0100... ¿Cuándo es la B? La A, perdón. 01001... 0, 1, 0, 0 y la vez 0, 0, 1, 0 y termina con 0, 0, 0, 0, 0, 0, 0, 0.

Esta chorrera de bits de ceros y unos es el código binario que representa cabo. ¿Se entiende? ¿Sí? ¿Sí o no? Bueno, esperemos que sí. Bien. Bueno, entonces, ya hemos visto cómo se representan los caracteres y cómo se representan las cadenas de caracteres. Ahora vamos a ver distintas formas de representar números, que sería el otro tipo de datos habitual que manipulan las computadoras, los tipos básicos por lo menos, ¿no?

Los caracteres son básicos, las cadenas de caracteres o strings son básicos. Lo otro que es básico son los números. Bien, para los números el primer tipo que vamos a considerar es lo que podemos llamar el tipo natural. Que esto es entero sin signo. Bien, para el tipo natural, o sea, para los enteros sin signo, ¿cuál piensan ustedes que es la representación más directa, la que uno primero piensa para enteros sin signo? el número expresado en base 2. Eso se llama representación binaria.

La representación binaria lo que hace es a un número n lo representa como la expresión en base 2 del número n.

## 01:31:34 – 01:36:40

Importante. En M bits. M o N es que uso en las notas. No uso N, minúscula. Vamos a estar coherente con las notas, así. Bien. Bien. Y acá vamos a detenernos un minuto para volver a insistir en algo que ya dijimos y fuimos adelantando en la clase anterior. El código binario que va a representar un número natural n va a coincidir...

por lo menos en su parte significativa, con la expresión en base 2 de ese número. Pero no es la expresión en base 2 de ese número. Es una representación en binario. ¿Se acuerdan que esto ya lo vimos de pasada? ¿Se acuerdan cuál es la diferencia fundamental que dijimos, adelantamos anteriormente? ¿Existe entre la representación a través de un código binario de un número y su expresión en base 2? La cantidad de bits, sí. ¿Y cómo impacta eso? Que la cantidad de bits que puede tener esa representación es un número finito de bits, en este caso n.

Y por tanto, ¿qué sucede? Mientras que todo número es expresable en base 2, ¿qué pasa con sus representaciones en binario? Si lleva más n bits, no se puede representar. Por tanto, hay una propiedad muy importante que tienen las representaciones de números, que es lo que se llama el rango. el rango de la representación me dice cuáles son los números que puedo representar usando una representación particular, un sistema de codificación particular. Para el caso de representación binaria para n bits, ¿cuál es el rango de los n que yo puedo representar con n bits?

Primero, ¿mayor o igual que qué? Bueno, ya acá dije que es entero sin signo, así que para empezar es mayor o igual que 0. ¿Y menor o igual que qué? 2 a la n menos 1. Lo cual... Parece razonable, ¿no? Con n bits, ¿cuántas combinaciones de 0 y 1 tengo? 2 a la n, ¿no? Entonces, si yo tengo 2 a la n combinaciones posibles y una de 0, el número máximo es 2 a la n menos 1, menos 1. No, perdón, 2 a la n menos 1.

Por ejemplo, con 4 bits... ¿Cuál es el rango? Va de 0 a 15. ¿Por qué? Porque 15 es 2 a la 4, 16 menos 1 da 15. Y el otro día justamente hicimos la tablita y vamos del 0 al 15 con 4 bits. ¿De acuerdo? 1, 1, 1, 1 es 15. Bien. Hay otras propiedades... que nos va a interesar estudiar de las representaciones. Vamos a hablar de tres propiedades.

Cantidad de ceros, o dicho de otra forma, ¿cuántas representaciones posibles tiene el cero? Acá es bastante trivial la respuesta, ¿cuántas tiene? Una, ¿no? Hay un solo código binario que representa el cero. O sea, esta propiedad es uno en este

## 01:36:41 – 01:41:38

caso. La otra es, ¿conserva el orden? ¿Qué quiere decir esto? Quiere decir... Si yo en lugar, o sea, dado que no tengo los objetos, para comparar uso los códigos binarios y comparo los códigos binarios como si fueran números en base 2. Lo que me da la comparación entre representaciones, el orden que me da eso, coincide con el orden de los objetos representados. También aquí la respuesta a esta pregunta es trivial. ¿Por qué es trivial la respuesta?

Porque justamente estoy usando para la representación la base 2, la expresión en base 2. Con lo cual, el orden de los códigos binarios que representan a los números es el mismo que los números. ¿Se entiende? O sea, la pregunta conserva el orden, se responde muy fácil y se dice sí. Y la tercera propiedad que me va a interesar de toda representación, que también en este caso la respuesta va a ser bastante trivial, es... ¿Conservo operaciones? ¿Qué quiere decir esto? Si yo las operaciones aritméticas... Suma, resta, multiplicación, división.

La hago con la representación en vez de con los números. Porque lo que tengo son las representaciones. ¿El resultado que obtengo es la representación del resultado? Bueno, acá la respuesta es sí. ¿Por qué? Y bueno, porque es obvio que si yo... Si yo usé las expresiones en base 2, hago las cuentas con las expresiones base 2, es como hacer las cuentas con los números. Pero como escuché por ahí, alguien se ha dado cuenta de un detalle. ¿Cuál detalle?

El sí está condicionado a qué? A que el resultado sea representable. Pero eso en definitiva es una regla que yo asumo. Obviamente, yo no puedo pretender que si el resultado de la suma no es representable, yo sumando las representaciones de los operandos me dé la suma. Sería algo medio ilógico que yo esperara que algo que no es posible se convierta en posible. Si la suma de dos números no es representable en la representación binaria de n bits que estoy considerando, Mal puedo esperar que sumando las representaciones me dé la representación de la suma.

O sea, sería una expectativa infundada. Yo no puedo esperar eso. Entonces, cuando yo quiero saber si considero las operaciones, siempre estoy asumiendo en esa pregunta que el resultado de la operación es representable. Si no, ni me preocupo. Ya sé que va a dar cualquier cosa, OK. ¿Se entiende? ¿Sí? Bien. Vamos a pasar ahora al tipo entero.

O sea, los números con signo, enteros con signo. Para los enteros, o sea, números con signo, incluido el cero, positivos, negativos y el cero, pero enteros, no fraccionales. tengo la posibilidad de usar varias representaciones distintas. Una de ellas es la representación

## 01:41:43 – 01:46:44

valor y signo. Esta representación... expresa o sea, representa el número n por Ahí ven que quiso huir. Bueno, ¿ahí qué puse? Puse el signo de n por 2 a la n menos 1 más el módulo, el valor absoluto de n expresado en base 2. Dicho de otra manera, más simple. De los n bits...

El más significativo es el signo. Y 1 significa negativo y 0 significa positivo. Y los n-1 menos... significativos es el valor absoluto. O sea, yo para la presentación tengo n bits. Elijo que el bit más significativo va a representar el signo del número. Si el bit más significativo es un 0, es positivo. Si es un 1, es negativo. Y los n menos 1 bit menos significativos representan el valor absoluto del número.

Siempre expresado en base 2, ¿no? Siempre lo expreso en base 2. ¿Ok? Bueno, como toda representación vamos a estudiar sus propiedades. ¿Cuál es el rango de la representación? N. ¿Entre qué números va? El número más grande positivo, ¿cuál es? 2 a la n menos 1, menos 1 porque tengo n menos 1 bits ahora. para expresar el valor absoluto. Hay un bit que ya lo usé en el signo, con lo cual me quedan n-1 bits. ¿Cuál es el valor más grande que puedo escribir en n-1 bits? Es 2 a la n-1, menos 1.

Bien. ¿Y cuál es el número que va acá? Menos eso, ¿no? O sea que hay un menos, 2 a la n-1, menos 1. ¿Sí? ¿Se entendió? Bien. No. Porque, a ver, tenés un bit más significativo, marca el signo. Acá tenés n menos un bit siempre. No sé quién preguntó. Entonces, el valor más grande, ya sea positivo o negativo, es el mismo.

Es el valor más grande que puede fabricar con n menos 1 bits. Yo sé por dónde viene tu duda.

## 01:46:44 – 01:51:40

Y vamos a descubrirla cuando contestemos esta pregunta. ¿Cuántas representaciones del 0 tiene esta representación? 2. ¿Cuáles son? Vamos a ver el ejemplo para 4 bits, para no escribir mucho. El 0, 0, 0, 0. Y el 1, 0, 0, 0. O sea, el 0 positivo y el 0 negativo son dos representaciones del 0. Por eso que el rango es simétrico. Normalmente, cuando tenés un rango simétrico, el problema es que tenés dos representaciones del 0.

Es típico. ¿Se entendió? Siguiente pregunta. ¿Conserva el orden? La respuesta es no. ¿Por qué no? Porque los códigos binarios correspondientes a los negativos, si yo los ordino, quedan después de los códigos binarios que corresponden a los positivos. ¿No? Por ejemplo, en el código de 4 bits, el 1111, que es el código binario más grande, ¿no?

De 4 bits. ¿A qué número representan este sistema? ¿Menos? Menos 7. ¿No? Y el código 0110, ¿a qué representa? El 6, ¿no? ¿El 1111 es posterior o anterior al 0110 en 4 bits? Posterior. Entonces, el código que representa el menos 7 es posterior al código que representa el 6.

Obviamente, el orden de los códigos binarios que representan los números no es el mismo que el orden de los números. Con lo cual, la respuesta correctamente, como ustedes dijeron, es no. ¿Conserva operaciones? Esto es decir, si yo opero, hago las cuentas con los ojos cerrados con los códigos binarios. ¿Es lo mismo que operar con los representados? No. Se te va de rango o depende. Por ejemplo, menos 1 y menos 3. Vamos a hacer el ejemplo.

Menos 1 y menos 3. Vamos a sumar. Menos 1 más menos 3. ¿Qué tiene que dar? Menos 4. ¿Qué tiene que dar? Menos 4. ¿Es representable? Sí. En los 4 bits. Pesan siempre en 4 bits, ¿no? Sí, es representable.

Vamos a ver. Menos 1, ¿cuál es? 1, 0, 0, 1. Menos 3 es? 1, 0, 1, 1. Hago la cuenta. 1 más 1, 0 me llevo 1. 1 más 0 más 1... 0 me llevo 1. 1 más 0 más 0 da 1. No me llevo nada. 1 más 1 da 0.

Me llevo 1. Quedaría 1 acá. Si me quedo con los 4 bits que tengo que quedarme, eso dio el código que representa qué número. Al 4 positivo. ¿No? O sea, que operar con dos representaciones, operar con las representaciones de dos números cuyo resultado daba un número representable, no obtuvo como resultado la representación del resultado, valga el juego de palabras. Con lo cual, la respuesta a esta pregunta es no.

Bueno, digamos que no es una representación que tenga muchas propiedades interesantes. Tiene dos ceros, no conserva el orden, no conserva las operaciones. ¿Por qué piensan ustedes que la mencionamos?

## 01:51:45 – 01:56:38

Es fácil. La razón es que es fácil la implementación. ¿Por qué? Porque si yo aíslo el signo y aplico la regla de signo, Me quedo con el mismo significativo, ese es el signo. Aplico la regla de signos, después opero con el módulo y entonces las operaciones, si bien no son directas, son fáciles de hacer. Y es una rotación simple. Entonces, en algún caso puede interesar. No es muy usado. ¿Por qué? Porque hay otras que tienen alguna propiedad más interesante que esta.

Vamos a ver... otra representación que es la representación desplazamiento la representación desplazamiento al número n lo representa con la expresión en base 2 de n más d en n bits. Y asumiendo que n más d es positivo. O sea, n más d tiene que darme positivo. O sea, n puede tener signo, pero n más d no.

n más d es un natural que lo expresa en base 2 y listo. ¿Ok? Rango. Se escuchan las faltas. ¿Cuál es el más negativo que puedo representar? Menos de. ¿Por qué? Porque en ese caso obtengo el código binario cero, que es el más pequeño código binario que puedo considerar. ¿No? Es la expresión en base de 2 del 0.

¿Cuál es el más grande? ¿2 a la n? Sí, señor. 2 a la n menos 1, que es el número más grande, menos d, que fue lo que usé para el otro lado. Los negativos. Los negativos. Normalmente no se usa cualquier D. Se eligen dos posibles. 2 a la N-1 o 2 a la N-1-1. Por ejemplo, para 4 bits... El D podría ser 8 o 7. ¿Ok?

¿En qué me cambia si uso uno u otro? Ahora vamos a ver. Primero contestemos, ¿cantidad de ceros?

## 01:56:51 – 02:01:53

Cantidad de ceros, uno solo. ¿Conserva el orden? La respuesta es sí, conserva el orden. En este caso, los códigos binarios correspondientes a los positivos están después de los códigos binarios correspondientes a los negativos. ¿Por qué? Porque el 0000, el 4 bits, ¿a quién representa? Representa al más negativo. Y el 1111 en 4 bits, ¿a quién representa? Representa al más positivo. Entonces están ordenados. Los códigos binarios están en el mismo orden que los números.

Ahora bien, dado que los positivos están ordenados respecto a los negativos, ¿qué característica van a tener los códigos binarios de los positivos en general? ¿Qué va a pasar con su bit más significativo? ¿Qué valor va a tener? Si uso una de estas dos variantes, me voy a ubicar el D casi en la mitad del rango. Con lo cual voy a separar que los negativos por un lado y los positivos por otro. Y los positivos van a tener su BIM más significativo en 1. Los negativos van a tener su BIM más significativo en 0.

¿Y qué cambia en elegir este o este? Cambia qué valor va a tener el bit más significativo del 0. Por ejemplo, si para 4 bits yo uso el D igual 8, ¿cuál va a ser 0? La representación en desplazamiento del cero. Repito la pregunta. Si uso D, la primera opción, esta, para N igual 4... Esto implica que este D es igual a 2 a la 3. Esto es 8. Mi pregunta. Para L igual 4, o sea, códigos binarios de 4 bits, y D igual 8, elegir de arriba, ¿cuál es la representación en el código binario desplazamiento del 0?

Perfecto. 1, 0, 0, 0. ¿Bien? Si fuera este, ¿no? n igual 4 con el cual d es igual 7. ¿Cuál sería la representación binaria del 0 en este sistema? 0, 1, 1, 1. Exacto, es la representación de D. Bien, ¿y qué notan ustedes en los dos ejemplos que puse? ¿Qué pasa con la representación del 0? En el caso de arriba es 1, 0, 0, 0. En el caso de abajo es 0, 1, 1, 1.

Vinculenlo a lo que hablamos hace un rato. ¿Qué características tienen los positivos y qué características tienen los negativos? El bit más significativo de los positivos es 1. El bit más significativo de los negativos es 0, siempre que use cualquiera de estos des. La diferencia está en que en este caso... el bit del cero, el bit más significativo del cero, es el mismo que los positivos. Y en este caso, el bit más significativo del cero es igual que el de los

## 02:01:55 – 02:06:55

negativos. Entonces, esto me modifica de alguna forma lo que sería algo así como la pertenencia del cero al mundo de los positivos y al mundo de los negativos. No tiene demasiadas consecuencias, pero si ustedes tuvieran que elegir por razones de, como se dice, de coherencia, ¿cuál elegirían? El de arriba, ¿por qué? Para que el cero sea un positivo, que en definitiva es lo que uno está acostumbrado.

A tratar el 0 por positivo y no por negativo. ¿Bien? Bueno. Nos falta contestar. ¿Conserva operaciones? La respuesta es... Sí dicen por allá, no dicen por acá. Bueno, se abrió la discusión. A ver, argumentemos. ¿Por qué sí? ¿Quién fue que dijo que sí? Sí, ¿por qué sí? ¿Por qué sí?

Bien, más que una argumentación lo que estás haciendo es una pregunta. A ver, ¿quién dijo no? ¿Por qué? Exacto. ¿No? O sea, se ve acá. Si yo tuviera que sumar N1 y N2, sumaría N1 más D más N2 más D. Eso me queda N1 más N2 más 2D. No es la representación de N1 más N2. Por más que fuera representable, sumar los códigos no da. La respuesta es no. Con lo cual respondemos a tu pregunta.

El tema del orden no tiene que ver con el tema de separación. Sin embargo, el tema que conserve el orden es una característica interesante y destacable de esta representación. Y ustedes van a ver que si bien no se usa en forma independiente, esta representación se usa como parte de otra que vamos a ver más adelante, justamente porque tiene la virtud de conservar el oro. Bien, para terminar... Vamos a ver la representación complemento a 1. En la representación complemento a 1, el número N se representa...

de la siguiente manera si es positivo 0 lo representó como la expresión en base 2 y si es negativo lo representó como Su valor absoluto expresado en base 2 al que se le hace la operación complemento a 1. La complemento a 1 está representada por el techo, por la barra arriba. ¿Qué significa complemento a 1? Muy sencillo. A cada bit de la representación de la expresión lo cambio por su opuesto.

Si el bit es 0, lo cambio a 1. Si el bit es 1, lo cambio a 0. ¿OK? Entonces, vamos a estudiar las propiedades de rango. ¿Qué rango tiene? Y aquí no está tan fácil ver qué rango tiene. Vamos a dar un ejemplo para ver si nos damos cuenta. Por ejemplo, vamos a considerar siempre el 4 bits. Vamos a considerar, por ejemplo, el 7, el número 7 positivo.

## 02:06:55 – 02:10:10

¿Qué representación tendría? En principio positivo tendría representación 0, 1, 1, 1. ¿Verdad? Si quisiera representar el menos 7. ¿Qué representación tendría? 1, 0, 0, 0. Esto es el 7, esto es el menos 7. A su vez, el 0, 1, 1, 0 es el 6. Y así hasta el 0, 0, 0, 1, que es el 1. Y el 0, 0, 0, 0, que es el 0. Ahora bien, el menos 6, ¿cuál sería? 1, 0, 0, 1.

Esto es el menos 6. Y así hasta el 1, 1, 1, 1. ¿Qué sería? El 0. Sería el menos 0. Y aquí tendríamos el 1, 1, 1, 0, que sería el menos 1. Y aquí los que quedan. ¿De acuerdo? Entonces, ¿cuál sería el rango? n puede ser mayor o igual y menor o igual. 2 a la n menos 1, menos 1.

Y menos 2 a la n menos 1, menos 1. ¿No? Fíjense en que positivos con 4 bits pueden representar de 0 a 7 y negativos también hasta 7. Sí. Bueno. El problema que con eso también tendrías que decir si el menos 6 no es igual que el 9. ¿No? Por eso es que yo defino un rango que sea consistente con esa situación y lo resuelvo. ¿No?

¿Y qué criterio empleé? Nuevamente, ¿qué distingue a los negativos de los positivos? No, lo que distingue es el B más significativo. ¿No? Conserva, dijimos, cantidad de ceros. ¿Cuántos ceros tiene? Dos. ¿Conserva orden? No. ¿Conserva operaciones? No. Pasa lo mismo que hoy, sumen cualquier negativo con otro negativo que dé representable, menos uno más menos dos, menos uno más no cero, y les va a dar un positivo.

Entonces esto es no. Ustedes se preguntarán, ¿para qué sirve esto? No, bueno, como representación la verdad no sirve para nada. Sin embargo, el complemento a uno... Es parte de la representación que vamos a ver el viernes, que es la que se usa en definitiva, que es complementa 2. Nos vemos el viernes.
