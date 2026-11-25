---
id: "T04_2014_clase_09_memorias_1"
curso: "Arquitectura de Computadoras"
categoria: "por_tema"
tema_codigo: "T04"
tema: "Circuitos secuenciales, flip-flops, contadores y memorias RAM"
tipo: "teorico_2014"
anio: 2014
numero: 9
titulo: "Clase 2014 #09: Memorias I"
duracion: "02:14:29"
fragmentos: 27
subtitulos: 1812
palabras: 13186
fuente_vtt: "OpenFING/Teorico_2014/vtt_originales/2014_clase_09_memorias_1.vtt"
archivo_jsonl: "OpenFING/Teorico_2014/2014_clase_09_memorias_1_fragmentos.jsonl"
---

# Clase 2014 #09: Memorias I (2014)

- **Tema:** T04 — Circuitos secuenciales, flip-flops, contadores y memorias RAM
- **Tipo:** Clase teórica (2014) | **Año:** 2014 | **Duración:** `02:14:29` | **Fragmentos:** 27 | **Palabras:** 13186
- **VTT original:** `OpenFING/Teorico_2014/vtt_originales/2014_clase_09_memorias_1.vtt` | **JSONL RAG:** `OpenFING/Teorico_2014/2014_clase_09_memorias_1_fragmentos.jsonl`

> **Nota para agentes de IA:** Transcripción automática depurada en párrafos sin invención ni corrección académica del texto hablado. Contrastar términos técnicos contra `02_Apuntes_Teoricos/` y citar `id` + marca temporal.

## Índice de bloques (5 min)

| Bloque | Rango | Palabras | Inicio texto |
|---:|---|---:|---|
| `p001` | `00:00:17 – 00:05:18` | 454 | Buenas noches. La vez pasada estuvimos viendo el tema de las ROMs, las Read... |
| `p002` | `00:05:22 – 00:10:13` | 528 | El tamaño y la organización, es decir, cuántos bits equivalentes, ya sea ce... |
| `p003` | `00:10:30 – 00:15:33` | 515 | Primero vimos el caso en el cual la ROM que quería construir tenía un tamañ... |
| `p004` | `00:15:34 – 00:20:36` | 608 | Vale lo que valga el de cero correspondiente a la ROM, o la ROM de abajo o ... |
| `p005` | `00:20:36 – 00:25:36` | 439 | Y bueno... Nada, desperdicio la mitad de los bits y conecto solamente la pa... |
| `p006` | `00:25:43 – 00:30:44` | 430 | Por ahí. Algo parecido a lo que hicimos acá, ¿no? ¿Acá qué hicimos? Acá, si... |
| `p007` | `00:30:45 – 00:35:46` | 436 | No desperdicio bits, pero necesito lógica. Necesito algo adicional. Entonce... |
| `p008` | `00:35:47 – 00:40:48` | 617 | Porque el A15 ahora va a entrar en la ROM en el chip select, que es el chip... |
| `p009` | `00:40:48 – 00:45:46` | 582 | construir estas cosas, estos arreglos. En particular, este. Porque dijeron,... |
| `p010` | `00:45:51 – 00:50:53` | 464 | y si esa entrada está en cero, Los dos transistores están cortados. Desde e... |
| `p011` | `00:50:53 – 00:55:55` | 500 | Esto es lo que se llama el OR cableado. Y es posible por esta propiedad elé... |
| `p012` | `00:55:55 – 01:00:56` | 620 | programa particular, otro que se guarda es el llamado POST, el Power On Sel... |
| `p013` | `01:00:57 – 01:05:58` | 603 | resolvió el problema de logística del stock. O sea, no me clavaba con las R... |
| `p014` | `01:05:58 – 01:10:59` | 507 | mercurio, esas grandotas, y con un hilo caliente le rompe el vidrio exterio... |
| `p015` | `01:10:59 – 01:16:04` | 575 | común hoy. ¿En qué, por ejemplo? A nivel de computadoras. ¿Eh? En los pendr... |
| `p016` | `01:16:04 – 01:21:05` | 444 | muchos más impactos que el firmware tradicional. Entonces la frontera se es... |
| `p017` | `01:21:06 – 01:26:12` | 504 | Y entonces, el NOR de arriba tiene como entrada R y además tiene como entra... |
| `p018` | `01:26:13 – 01:31:12` | 493 | dice Q, dice Q barra. Para terminar de especificar este circuito, ¿qué tend... |
| `p019` | `01:31:16 – 01:36:16` | 489 | Bueno, sí, definitivamente es un circuito raro este, ¿no? Porque hay dos si... |
| `p020` | `01:36:17 – 01:41:16` | 509 | Y si este a veces es 1, 1 cualquier cosa da 1, que negado da 0. Las dos sal... |
| `p021` | `01:41:18 – 01:46:18` | 544 | Y como Q es 1, ¿no? 1 or 0 da 1, que negado da 0. Eso es consistente. La ot... |
| `p022` | `01:46:20 – 01:51:19` | 392 | No puedo determinar la salida. Entonces, el fabricante, o la teoría, me dic... |
| `p023` | `01:51:20 – 01:56:18` | 417 | ¿Cómo arreglábamos eso? ¿Cómo dijimos que podíamos atacar el problema de es... |
| `p024` | `01:56:21 – 02:01:22` | 384 | Va a estar en el modo, me acuerdo de lo último que hice, me acuerdo del últ... |
| `p025` | `02:01:22 – 02:06:23` | 437 | siguiente? Cero. Uno. Bien. Acá hay algo medio raro. Habría que explicarlo,... |
| `p026` | `02:06:23 – 02:11:23` | 389 | Quedó con ese valor. ¿Ok? ¿Quedó claro el flip-flop tipo D? ¿Sí? ¿A qué se ... |
| `p027` | `02:11:33 – 02:14:29` | 306 | Y en cada flanco del reloj, ¿qué va a hacer? Va a pasar de 1 a 0, en el sig... |

---
## 00:00:17 – 00:05:18

Buenas noches. La vez pasada estuvimos viendo el tema de las ROMs, las Read Only Memories, las memorias de solo lectura, que dijimos en definitiva que... que eran las ROMs. Ya nos olvidamos. Tan rápido. ¿Qué? Un circuito. Bien. ¿Algo más?

Un circuito es muy genérico, ¿no? O sea, ¿son un televisor, por ejemplo, un circuito de televisión? Una especie de mapeo. Un circuito combinatorio. Perfecto. Efectivamente las ROMs son, en definitiva, un circuito combinatorio. ¿Por qué? ¿Por qué es un circuito combinatorio? ¿Qué es lo que define que un circuito sea combinatorio? Que la salida actual depende solamente del estado actual de las entradas. Perfecto.

Y como tal, efectivamente las ROMs son un circuito combinatorio. Ahora bien. Es un circuito combinatorio que se construye y se especifica de una manera particular. ¿Y cuál es esa manera particular? O sea, ¿qué es lo que distingue la ROM de otros circuitos combinatorios posibles? ¿No recuerdan? ¿No se les ocurre qué es lo que hace distinto una ROM del circuito mayoría? Por ahí puede ser. Es decir, en la forma en que yo construyo una ROM, lo que hago, en definitiva, es tener un array o un arreglo de bits.

O sea, un arreglo de palabras, cada palabra tiene n bits. Entonces, si yo tengo m entradas y n salidas en ese circuito combinatorio, yo lo estoy viendo, lo estoy interpretando e incluso lo estoy fabricando como si fuera un arreglo de 2 a la m palabras, o sea, posiciones, elementos del arreglo, cada uno de esos elementos de n bits. Y esa es la diferencia entre una ROM y un circuito combinatorio cualquiera. Que es, siempre la ROM la construyo como ese arreglo de elementos. ¿Y se acuerdan cómo se hacía esa construcción? ¿A través de qué? Cuando vimos cómo construir el circuito interno de una ROM, vimos que lo que hacíamos era básicamente, por ejemplo, he puesto por ahí un decodificador que eligiera cuál era la palabra, cuál era el elemento del arreglo, y luego se activaban ANDs que elegían el 0 o el 1 para el correspondiente bit de esa palabra elegida por el decodificador.

Entonces el circuito combinatorio ROM siempre tiene al menos todas las ANDs que van a dar un 1. Podríamos obviarnos las AND que dan 0. Pero de hecho, vamos a ver más adelante hoy, que las técnicas constructivas en realidad no prescinden de esas ANDs o de esos bits que no se usan. No más que no se usan, que son cero en realidad. Bien. Entonces, dijimos que como todo circuito combinatorio, las ROMs se especificaban mediante... La definición de sus entradas, sus salidas y ¿qué más?

Las entradas y salidas determinaban qué y qué de la ROM.

## 00:05:22 – 00:10:13

El tamaño y la organización, es decir, cuántos bits equivalentes, ya sea ceros o unos, tenía la ROM, esta memoria, y... La organización significaba, en definitiva, cuántas palabras de cuántos bits cada palabra. Lo que dijimos hoy. Si tengo m entradas y n salidas, son 2 a la m palabras de n bits cada uno. Bien. Y para terminar de especificar una ROM, aparte de su tamaño y su organización, que es una forma de decir, en definitiva, cuántas entradas y cuántas salidas tiene. ¿Qué más tengo que dar? La tabla de verdad, o dicho de otra forma, ¿qué estoy dando con la tabla de verdad de la ROM?

¿Qué es lo que digo de esa manera? El contenido. Entonces tengo que decir el tamaño, la organización, o sea, entradas y salidas, y la tabla de verdad, es decir, el contenido. ¿La tabla de verdad es la única forma de especificar el contenido de una ROM? No. ¿Cuál otra estuvimos hablando la vez pasada? Escribir un programa llamado programa generador. Un programa que, como resultado de esa ejecución, me diga o me genere, de alguna forma, todas y cada una de las palabras, los contenidos de cada palabra de ese arreglo que constituye la ROM. ¿OK?

Bien. Entonces, luego dijimos que una aplicación de las ROMs posible, ¿cuál era? ¿Qué puedo hacer con ROMs? ¿Perdón? Sí, pero eso es una necesidad que tengo a consecuencia de lo que estoy preguntando. ¿Perdón? Bueno, sí, la ROM efectivamente lo que hace es tener esa tabla de verdad o ese contenido en forma permanentemente almacenada en esa memoria, en esa lectura. Pero ¿para qué me sirve tener esa tabla de verdad? ¿Para qué hago con eso?

Exacto. Lo que puedo hacer es implementar funciones booleanas. Y básicamente puedo implementar cualquier función booleana de M entradas y N salidas. Alcanza con definir la tabla de verdad y cargar, fabricar la ROM con esa tabla de verdad, la que corresponda a la función booleana que quiero implementar. Entonces, la ROM me permite implementar genéricamente Porque en definitiva va a depender solo del contenido de la ROM, que yo le pida al fabricante que incluya en su diseño, en la fabricación, me diga, bueno, esta ROM yo la quiero con este contenido.

Le doy la tabla de verdad o le doy el programa generador. Entonces, las ROMs me permiten implementar funciones booleanas cualquiera, la que yo quiera, siempre y cuando, por supuesto, que... Siempre y cuando tenga la ROM apropiada para implementar la función booleana que yo quiero. ¿Y qué problema me puedo enfrentar? Me puedo enfrentar al problema que no exista o que nadie fabrique una ROM con el tamaño y la organización apropiadas a la función booleana que yo quiero implementar. Y ahí entonces, cuando no existe esa ROM, ¿a qué puedo recurrir? A ver, así es lo que decía el compañero de atrás. Puedo construir la ROM que yo necesito a partir de ROMs que están disponibles.

Y la vez pasada vimos dos técnicas, dos estrategias, de hacer esto, de hacer arreglos de ROMS para atacar dos problemas o dos clases de situaciones. La primera, ¿cuál fue? La primera que vimos.

## 00:10:30 – 00:15:33

Primero vimos el caso en el cual la ROM que quería construir tenía un tamaño de palabra mayor que las ROM que tenía disponibles. Pusimos el ejemplo, me acuerdo cuántos bits tenía de entrada, pero recuerdo que dijimos que hemos construido una ROM... Ah, creo que era un sumador de 8 bits, ¿no? 2 a la 16 posiciones de 8 bits cada posición, de 8 bits de salida. Y las ROMs que tenía eran de 16 bits de entrada, pero de 4 bits de salida. Entonces, ¿qué hicimos? ¿Se acuerdan que en ese caso colocamos dos ROMs así?

Y acá teníamos del D7 al D0. Y acá teníamos de la 15 a la 0. Y de aquí íbamos aquí. Y de aquí íbamos aquí en todas las entradas. Entonces, cuando teníamos ROM disponibles que tenían menos bits de salida que las que yo precisaba, lo que hacía era usar la cantidad apropiada de ROM. En este caso alcanzaba con 2. Y las colocaba de esa forma, donde una de las ROMs suministraba los bits menos significativos de la palabra de salida y la otra ROM suministraba los bits más significativos de la palabra de salida. Este es uno de los casos que vimos.

¿Cuál era el otro caso? Que necesitábamos una ROM de mayor cantidad de palabras que las ROMs que disponíamos. O sea, disponíamos ROMs de la misma cantidad de bits de salida, pero de menos palabras. Entonces, por ejemplo, en vez de tener 65,536 palabras de 8 bits, o sea, ser de 64 K, K bytes, las ROMs que disponía tenían 32,768 palabras de 8 bits. O sea, tenían 32 K. Entonces, si tenían 32K, quiere decir que tenían 15 bits de entrada. Y en ese caso lo que hicimos el otro día fue también usar dos ROMs.

Obviamente también el número es el mismo. La diferencia es que ahora teníamos que del A14 al A0 hacíamos lo mismo. Volvíamos en paralelo en todas las entradas. Pero con la salida teníamos que hacer algo distinto. Acá teníamos todas las salidas. Teníamos del D7 al D0, tanto en esta como en esta. Y lo que hacíamos era usar un MUX para cada una de estas líneas. Hoy vamos a dibujar el MUX. Y lo que hacíamos era... con el A15, elegir entre este y este, y acá abajo elegimos, esto sigue para acá, acá está así, acá está así, y acá elegimos entre este de 0 y este de 0.

Y acá pasamos por la OR. Y esto es el DAL de cero de la ROM compuesta. Acá pasamos por la OR. Y nos da también esto. Entonces, fíjense que así como está dibujado, cuando el A15... está en cero del MUX que está aquí, de las dos ANTS del MUX y de este MUX. ¿Cuál es la que, de alguna manera, deja pasar la información de la ROM? Cuando A15 está en cero.

Cuando A15 está en cero... La salida de la AND de arriba está siempre en cero, esta y esta, mientras que la salida de la AND de abajo, ¿cuánto vale?

## 00:15:34 – 00:20:36

Vale lo que valga el de cero correspondiente a la ROM, o la ROM de abajo o la ROM de arriba, dependiendo de cuál MUX considere. Al de cero por acá y al de siete acá. O sea... Cuando el AS15 es 0, la salida D0 va a ser igual a quién? Al D0 aportado por esta ROM. Y la salida D7 va a ser igual a la salida D7 aportada por esta ROM. En cambio, cuando el AS15 valga 1, esta salida D0 de la ROM compuesta... va a ser aportado, el valor va a ser aportado por... ¿Cuál? Por esta de arriba.

¿Por qué? Porque al ser 1 a 15, esto está negado, esta AND tiene salida 0, siempre. Por lo tanto, la salida de 0 va a depender de la salida de esta AND, que tiene su entrada de control, por decirlo así, en 1, y tiene su otra entrada en D0 de arriba. Y lo mismo pasa con el de 7. Cuando A15 es 1, el valor de 7 de la salida de la ronda compuesta va a ser igual que el valor de 7 de la salida de la ronda arriba. ¿Estamos de acuerdo? ¿Se entiende esto? Bien. Entonces, esto es lo mismo de decir que... Esto es lo mismo que decir que las direcciones...

más chicas, las direcciones más pequeñas, ¿quién las aporta? ¿Dónde están los contenidos de la ROM compuesta de las direcciones más bajas? ¿Están en la ROM de abajo o la de arriba? Están en la ROM de abajo. Y las direcciones más altas están en la ROM de arriba. Fíjense que en el otro dibujo lo que hacía la ronda arriba era poner los bits más significativos de cada palabra y la ronda abajo los bits menos significativos de cada palabra. En este esquema, en esta situación, lo que hace la ronda arriba es poner el contenido de todas las palabras de las direcciones altas, de las direcciones más grandes, de la mitad superior de las direcciones. Mientras que la ROM de abajo pone los contenidos, o sea, suministra, entrega los contenidos, contiene los contenidos de la ROM en las direcciones de la mitad inferior.

¿Se entiende la diferencia? Uno aporta bits y el otro aporta direcciones. Bien. Habíamos dicho el otro día que la mayor parte de los problemas... como digo, casi todos los problemas de construir ROMs, se pueden llevar a una combinación de estas dos estrategias. Porque en general me va a pasar que la ROM que yo dispongo o que yo quiero construir es de más bits y de más palabras que las que tengo. Si simultáneamente es de más bits y de más palabras, bueno, primero tengo que emplear unas estrategias, conseguir una ROM de la cantidad o conseguir varias ROMs las que precise, de la cantidad de bits que precise, y luego ahí paso a usar la otra estrategia, que es con esos bloques, esas ROMs que acabo de construir, construyo a su vez una de mayor cantidad de palabras, usando la otra técnica, la otra forma de conexión.

¿Se entiende? Bien. Hay una situación... que no corresponde a ninguno de estos dos casos y que su encare es un poquito distinto. Y la situación es, quiero construir una ROM de palabra más pequeña que la que dispongo. Y quiero hacerlo de manera óptima, porque en definitiva, bueno, yo podría decir, Macanudo, yo tengo, por ejemplo, no tengo ROMs de 8 bits.

Prefiero construir una de 16 bits de entrada y 8 bits de salida y resulta que tengo de 16 bits de entrada y 16 bits de salida. ¿Qué podría ser?

## 00:20:36 – 00:25:36

Y bueno... Nada, desperdicio la mitad de los bits y conecto solamente la parte baja. Y, ok, los bits más significativos no me importa que tengan porque no los uso, no van a estar formando parte de la ROM. Pero ahí estoy desperdiciando. Si yo encuentro una ROM de 16 bits de salida, pero 15 bits de entrada, en vez de 16... Fíjense en qué sucede en ese caso. La cantidad de bits que tiene la ROM que dispongo, ¿es suficiente para construir la ROM que yo preciso? O sea, ¿tiene la misma cantidad de bits que los que preciso?

Repito, quiero construir 16 bits de entrada, 8 de salida. Tengo de 15 bits de entrada y 16 de salida. La cantidad de bits... de cada una de esas dos ROMs. ¿Cómo es? Uno es 2 a la 16 por 8. Y tengo 2 a la 15 por 16. Y son lo mismo, ¿no? Porque 16 ¿qué es? Es 2 por 8.

¿No? 2 a la 15 por 2 por 8 es 2 a la 16 por 8. O sea, la cantidad de bits tengo en los dos casos. Ahora bien. El problema entonces no es la cantidad de bits. ¿Cuál es el problema? El problema es la organización. O sea, el tamaño es el mismo. Pero la organización de la ROM de la que dispongo, que es la de abajo, la de 2 a la 15 por 16, no es la organización apropiada para el problema que quiero resolver, que necesita una ROM de 2 a la 16 por 8. ¿Cómo hago entonces?

Y bueno, tengo la ROM... Esta, la de... 2 a la 15... Por 16. Entonces, tengo de A14 a A0. Y acá tengo A14 a A0. Y acá tengo A15 a... De 15 a D0. De 15 a D0. Y yo necesito tener, por acá, D7 a D0. ¿Qué les parece hacer?

Les doy una pista. Vamos a identificar dos líneas particulares. Vamos a identificar dos que están juntas acá. Una es la D8 y otra es la D7. Bueno, ¿qué hacemos? ¿Qué hacemos? Bueno, a ver, después pregunto. Vamos a ver, vamos por ahí. Vamos a poner a 15, ¿no? A 15 es algo que todavía no usé. Y tu propuesta es...

La parte que no me gustó de tu propuesta es la palabra preguntar. ¿Preguntar qué? Sí. Es lo bueno del binario, ¿viste? Solamente son dos chances posibles. Y aprovechando eso, ¿qué hago? No hay ninguna pista en el pizarrón, alguna cosa que pueda servirnos. A ver, si yo tengo 16 bits y preciso 8, ¿qué es eso que puede ocurrir a ustedes?

## 00:25:43 – 00:30:44

Por ahí. Algo parecido a lo que hicimos acá, ¿no? ¿Acá qué hicimos? Acá, si A15 valía 1, devolvimos los 8 bits de esta, y si A15 valía 0, devolvimos los 8 bits de esta. Ahora, Nada me impide de imaginarme que estas dos que estaban separadas fueran una sola. Si fueran una sola, ¿en qué dibujo estamos? A ver, por supuesto, que esto fuera de 8 a de 15, ¿no? Entonces, ¿qué se les ocurre hacer? Y pongamos un multiplexor. O mejor dicho, 8 multiplexores, uno para cada línea de salida.

Acá tendremos las dos ANDs con la OR para generar el D7. Y esto se repite. Tenemos acá las dos ANDs con la OR para generar el D0. Y aquí de vuelta tendríamos el negado, el negado... Y esto sería el A15. Que iría directo en algunos casos. Y negado.

Acá me faltó dibujar los redonderitos. Bien. ¿Qué pondría en esta AND de arriba? Para generar el D7. D15. Pondría esta. ¿Qué pondría en esta AND de abajo para generar el de 7? De 7. ¿Qué pondría en esta AND de abajo para generar el de 0? De 0. ¿Y qué pondría en esta AND de arriba para generar el de 0? De 8.

Entonces, de esta forma, con una única ROM, en este caso, que tenía más palabras, pero tenía menos palabras, pero más anchas de más bits que la ROM que yo necesito, como el tamaño era el mismo, entonces pudo construirlo. Entonces ahora sí, combinando preferentemente estas dos y eventualmente usando esta táctica, una combinación de todos los elementos se puede recibir cualquier caso que se les plantee. ¿Se entendió? ¿Preguntas? Sí.

No te entendí. ¿Tenés 15 dónde? ¿15 qué? ¿Qué? De 15 entradas, sí. Sí. Pero ese fue el primer caso que dije. Pero... Está bien. Ah, vos decís desde el punto de vista económico. Bueno, lo que pasa es que desde el punto de vista económico, lo que sucede es que esto normalmente es más barato que una ROM.

Pero está bien, es válido. Si tu procedimiento es un tema estrictamente económico. Vos decís, bueno, en realidad, teníamos la chance de usar una ROM de 16x16, o sea, de 2 a 16x16. y usar solamente la mitad de esa ROM. Y elegimos usar una ROM más chica, la mitad de tamaño, perdón, la mitad de tamaño sin desperdiciar, digamos. O sea, en vez de usar la de 2 a 16 por 16, estamos usando la de 2 a 15 por 16 y la estamos transformando en una de 2 a 16 por 8.

## 00:30:45 – 00:35:46

No desperdicio bits, pero necesito lógica. Necesito algo adicional. Entonces, efectivamente, tenés razón. es discutible desde el punto de vista económico. Lo que pasa es que normalmente las ANTS y las SORS son baratitos. La otra tenés que construirla, la tenés que mandar a comprar. Después vamos a ver que hay otras tecnologías. Bien. ¿Preguntas? ¿Otras preguntas? Bueno.

Vamos a ver ahora lo que se llama... Chip select. Los fabricantes de ROMs analizaron estas situaciones y se dieron cuenta que, en particular, en este caso, que era un caso muy habitual, teníamos una situación. en la cual de alguna manera teníamos que combinar, hacer que en realidad una de las ROMs pasara por ANS para volver a cero su salida, o sea, para lograr que la salida en definitiva no impactara en el OR que iba a definir la salida de la ROM compuesta.

Entonces los fabricantes de ROM dijeron, y bueno, ¿por qué no hacemos algo? ¿Por qué no ponemos esta AND adentro de la ROM? Y le ponemos una entrada más a esa ROM que sea justamente la entrada de control de todas las AND. Esa entrada adicional se llama chip select o selección de chip. El chip select, que se anota CS, tiene esta lógica. Si es 0, dn-1 a d0 es igual a 0. Todo 0. Y si es 1, dn-1 a d0 vale lo que tenga que valer. 0, 1 en función del contenido.

O sea, si el chip select está en cero, las salidas de la ROM, todas las salidas de la ROM, las n salidas de la ROM están en cero. No importa las entradas de dirección, no importa en qué palabra, en qué elemento del arreglo estemos parados. Siempre cero. En cambio, si el chip select es uno, las salidas de la ROM tendrán el valor del contenido en la dirección que ellos seleccionan. Entonces, aprovechando el chip select, ¿cómo queda este circuito? Este circuito queda así. Voy a tener de vuelta el A14 al A0.

conectado a cada ROM y ahora que va a tener el A15 va a estar conectado al chip select de arriba en forma directa y a través de un NOT va a estar conectado a la de abajo y luego acá tendré ORS que acá tendré el D7 de esta OR con el D7 de esta y el D0 de esta De arriba con el D0 de abajo.

¿Se entiende? O sea, al pasar la SAN para adentro, el fabricante me simplificó el circuito. Ya no es preciso armar el MUX con la SAN y el OR. Alcanza con el OR porque...

## 00:35:47 – 00:40:48

Porque el A15 ahora va a entrar en la ROM en el chip select, que es el chip select que controla las ANDs de la salida y va a decir si todas las salidas son C o no. Entonces, fíjense en que si ahora el A15 es 0, este chip select tiene entrada valor 0. Si el chip select vale 0 en una ROM, sus salidas valen 0. 0, por lo tanto no afectan, no inciden en el valor de la OR, en la salida de la OR, el AS-OR, perdón. En cambio, como A15 es 0, negado me da 1, el chip select de la ROM de abajo está en 1. Por tanto, las salidas de la ROM de abajo están activas, van a tener el valor que tenga que tener. Podrá ser 0, podrá ser 1, cada uno de los bits en cada dirección.

Pero como están activas, lo que van a hacer, como son distintas de cero eventualmente, van a incidir sobre la salida de las ORs y por lo tanto el contenido de la ROM compuesta va a ser igual al contenido de la ROM de abajo. Cuando A1 se va a invertir el rol, como está negado el chip select de la ROM de abajo va a valer cero y sus salidas serán cero y en cambio el chip select de la ROM de arriba va a tener el valor 1 y las salidas van a ser coincidentes con los valores de la ROM de arriba. ¿Se entendió? Una aclaración que es importante. Nosotros en el curso este estamos viendo... la definición o la semántica histórica del chip select, la tradicional, por decirlo así, la que es solamente lógica.

En las ROMs modernas, desde hace algunos años, algunas decenas de años, el chip select, cuando va a cero, además de poner en cero las salidas, como que desconecta la alimentación de la ROM, deja de consumir o consume mucho menos. Tiene una función adicional de bajo consumo. Y las salidas quedan en otro estado que después vamos a ver. Pero nosotros en el curso vamos a entender, vamos a dar por supuesto, que el comportamiento del chip select es este, es puramente lógico. Si el chipset es cero, la salida es cero, nada más.

No tiene ningún efecto adicional sobre la ROM, sobre el circuito. Sepan, simplemente por cultura general, que eso no es cierto en las ROMs modernas. O sea, que además de este efecto, tiene otro que es un efecto de potencia consumida, de energía. ¿Ok? ¿Preguntas? Sí. Sí. Sí, porque prácticamente es agregarle un transistor más a cada vez. No hace nada. Para el fabricante es muy económico. Y tened presente siempre que lo más costoso de un circuito integrado es la cápsula.

O sea, agregar transistores adentro es muy barato. Por eso hace poco que así tenés que tener menos circuitos externos. ¿Pregunta? Bueno. Ahora vamos a ver otra cosa un poquito más complicada. Vamos a ver algo que se llama output enable o en español sería habilitación de salida. ¿Se acuerdan la vez pasada que había un compañero que estaba allá al fondo, no sé si hoy vino, que cuando dibujamos uno de estos circuitos quería unir las dos salidas?

Y tuvimos una discusión al respecto. Está allá el compañero. Bueno, ¿se acuerdan que yo le dije que era una mala idea? Pero también le dije que en realidad luego íbamos a ver Que eso que dije en principio, que rompía el equipo, quemaba todo y demás, era posible. Se podía hacer. Bueno, se puede hacer por esta funcionalidad que también los fabricantes de ROMS le incorporaron a sus circuitos para simplificar la vida de quienes quieren

## 00:40:48 – 00:45:46

construir estas cosas, estos arreglos. En particular, este. Porque dijeron, bueno, ya que pusimos las ANDs adentro de la ROM, ¿qué hacemos con las ORs? A ver, precisamos poner ORs externas. Y bueno, la tentación de hacer lo que le puso el compañero, que es agarrar los dos cablecitos, conectar un cable a cada D7 y unirlo, es una tentación difícil de resistir. Sabemos que el otro día, así como así, no funciona. ¿Por qué? Porque si yo hago esa unión, desde el punto de vista del lógico, estoy generando una situación inconsistente, porque estoy diciendo que 0 es igual a 1 potencialmente.

Y 0 no puede ser igual a 1. O sea, unir dos salidas, que una esté en 0 y otra en 1, es decir, 0 es igual a 1. Eso es lógicamente imposible. Desde el punto de vista eléctrico lo que sucedía era que quedaba un transistor conduciendo conectado a la fuente de alimentación y a su vez unido por un cable a un transistor que estaba conduciendo conectado a tierra. Eso significaba que tenía la fuente conectada a tierra. Si quieren hagan la prueba en su casa, agarren una pila, conecten dos cablecitos, uno de cada lado y hagan así, toquenlos, cada cable peladito, ¿qué va a suceder? primero, van a tener chispas. Y si lo hacen con una pila un poco grande, una batería grande, posiblemente tengan algo más que unas chispas.

Porque la pila, la batería, va a explotar eventualmente. Bien, o sea, y si en el medio de esos dos cablecitos, en vez de estar los cablecitos directos, puse un circuito integrado, imaginen lo que pasa. No queda nada. Bien. Bien. Entonces, ¿qué sucede? La electrónica viene en nuestra ayuda. Como los electrónicos, es decir, los de mi palo, no respetamos mucho la lógica, entonces se nos ocurrió decir, no hay dos estados, no es cero y uno solamente.

Hay tres estados. Lo que se llama el tridimensional. Creamos la lógica del tercer estado, la lógica de tres estados, o tri-state, que consiste en que además del cero y del uno, existe un tercer estado que se llama, de muchas maneras, típicamente se llama Z, o se llama estado de alta impedancia, o se llama... estado de desconexión. Y lo que es, en definitiva, es lo siguiente. Cuando una salida está en este tercer estado, es como aquel chiste que dice ni sí ni no, sino todo lo contrario.

Bueno, más o menos como eso. Es o cero o uno o todo lo contrario. Cuando yo coloco una salida en Z, en realidad la salida le importa nada qué valor tiene. Y el valor de esa salida quedará determinado por el resto del circuito. Se adapta, es un estado de estado indiferente. Le da lo mismo ser cero o ser uno. También se llama estado flotante, flota. Puede ir a cero o puede ir a uno. ¿Cuándo va a ser y cuándo va a uno? En realidad depende del resto del circuito del cual está conectado. ¿Cómo se logra este tercer estado?

Se logra haciendo esto. ¿Se acuerdan que dijimos que esto era una salida típica de un integrado? y que lo que sucedía era que este conducía y este estaba cortado, o este estaba cortado y este conducía. ¿Se acuerdan? Bueno, la técnica del tercer estado lo que consiste es agregar una entrada de control que se llama Opulent Level en el circuito integrado, que va a ir a controlar a estos dos transistores,

## 00:45:51 – 00:50:53

y si esa entrada está en cero, Los dos transistores están cortados. Desde el punto de vista lógico, siempre un transistor está conduciendo y otro cortado o al revés. Si este conduce y está cortado, se acuerdan que esto está en 1, porque va hacia la fuente. Y si este está cortado y este conduce, va a 0, hacia la Tierra. Ahora bien, cuando el lopo de Nebel está en 0... La salida no está habilitada. Esto lo que hace es, este está cortado y este está cortado. El OE igual cero implica esto.

Ninguno de los dos transistores conduce. Como ninguno de los dos transistores conduce, es como si esa salida no estuviera conectada. No aporta ni consume corriente. No hay forma que los electrones pasen por ninguno de los dos. Están los dos cortados. Es como haber agarrado la patita, esa que tienen en metálica para unirla al circuito impreso, hago una pinza y la corté. La arranqué. Arranqué la patita. No está. Entonces, al no estar conectado ni a la fuente ni a tierra, esto flota directamente.

O sea, claramente esto no es lógica. Este es un truco electrónico. Es un truco de circuito. O sea, el tercer estado no es un tercer estado lógico. Es un tercer estado eléctrico. O si quieren, desde el punto de vista eléctrico, hay dos estados posibles de salida. Habilitada o no habilitada. Si la salida está habilitada, puede estar en dos estados lógicos, 0 o 1. Y si la salida está no habilitada, no está en ningún estado lógico, ni en 0 ni en 1. Es como que no está.

Entonces, ¿cómo puedo hacer esto bien? Conopo de Nelbel. Acá tengo el output enable, acá tengo el output enable. Lo que hago es, el A15 ahora lo pongo en el output enable. Y lo que hago es, el D7 de arriba lo uno al D7 de abajo. Y hago lo mismo con el T0. ¿Por qué puedo hacer esto que el otro día dijimos que no podía hacer?

Exacto. Porque por la forma que manejé los Opus Enable, como un Opus Enable es el opuesto del otro, Solo una de las dos salidas, o la salida de ROM de arriba o la de ROM de abajo va a estar activada, la otra va a estar deshabilitada. Y si una ROM tiene sus salidas deshabilitadas, es como que no estuviera en el circuito. Y si, por ejemplo, la ROM de abajo no está en el circuito, acá no hay ningún problema. Esto sale por acá, esto sale por acá, listo. Y si al revés, la ROM que está con sus salidas deshabilitadas es la de arriba... Es como que no estuviera, está solamente ahí abajo, sale el DCV acá, el DCV acá, está todo bien.

## 00:50:53 – 00:55:55

Esto es lo que se llama el OR cableado. Y es posible por esta propiedad eléctrica que le ha dotado el fabricante de las ROMs a nuestras ROMs. ¿Se entiende? Este ejemplo que aquí hicimos para dos ROMs, o sea, para un OR cableado de dos entradas, se puede hacer para un OR cableado de N entradas. Supongan que quisiera poner 8 ROMs de esta forma. Puedo hacer un OR cableado entre 8, entre N ROMs.

¿Qué condición se tiene que dar? ¿Cómo tengo que manejar los output enable para poder hacer un OR cableado de N entradas? O sea, agarrar N cables y unirlos. Exactamente. N-1 de esas líneas que yo uno, de esas salidas que yo uno, tienen que estar desactivadas. Quiere decir que tienen que tener su output enable en cero. Solo un output enable puede estar en uno. Si yo tengo ese cuidado, el OR cableado funciona. Si yo no tengo ese cuidado, estoy en la situación que vimos la vez pasada y voy a romper el circuito.

O los circuitos, se romperá más de uno eventualmente. ¿Se entendió esto? ¿Sí? Bien. ¿Preguntas? ¿Preguntas? Vamos a ver un poquito de tecnología de ROMs. Bueno, las ROMs son lo que vimos hasta ahora y se construyen mediante compuertas, mediante transistores que se colocan en forma fija.

El fabricante que yo le pido la construye de acuerdo a la tabla de verdad, de acuerdo a el contenido, de acuerdo al programa generador o a lo que yo le diga que tiene que tener en cada lugar. Las ROMs, además de servir para implementar funciones booleanas, también sirven para En las computadoras, almacenar programas. ¿Qué programas se almacenan en ROMs en las computadoras? El programa básico que se almacena en una computadora es el programa que se debe ejecutar cuando se enciende la computadora. Porque después vamos a ver, la memoria que usa la computadora para ejecutar los programas y todo lo demás, es una memoria llamada volátil.

Quiere decir que necesita tener energía para estar operativa. Una vez que uno le quita la energía, la memoria se va. Entonces, las computadoras para poder tener un programa necesitan memorias permanentes. Los discos duros son un ejemplo de memorias permanentes o los discos ópticos. Como la información está almacenada en medio magnético, no dependen de tener energía eléctrica para conservar su valor. Las ROMs son otro ejemplo de circuitos de memoria tipo circuital o memoria electrónica. que conservan su valor, porque como están construidas físicamente para que siempre devuelvan lo mismo, es como si fuera una memoria que no se puede alterar y no precisan de energía eléctrica para conservar su valor.

Eso es una gran ventaja para los programas, los llaman el programa de boot, el programa que arranca la máquina y va a buscar el sistema operativo del disco. Ese programa siempre tiene que estar almacenado en una memoria permanente, una memoria de tipo ROM. Pero bien, dado que se usa para guardar software, para guardar programas, este

## 00:55:55 – 01:00:56

programa particular, otro que se guarda es el llamado POST, el Power On Self Test, o autotest de encendido, que prueba normalmente cosas básicas de la máquina para saber si está operativa. Pero bueno, también los PCs viejos guardaban lo que se llamaba el BIOS, el Basic Input Outputs Routines, o rutinas básicas de entrada y salida. Pero que vemos por ahora en el software inicial, digamos, en el software de carga del sistema operativo. Como todo software, ¿qué le sucede al software? Y tiene versionado, ¿no? O sea, hay que corregir bugs, hay que... agregarle funcionalidades, contemplar un nuevo modelo de disco o alguna cosa por el estilo.

Entonces, si ese software que precisa la máquina para arrancar está en una ROM y necesito actualizarlo, ¿qué va a suceder? Necesito cambiar la ROM, reemplazar directamente la ROM. Pero a tal punto que esa ROM que tenía original, que la construí, le pedí al fabricante, me la mandó, la coloqué en la computadora, barba, anduvo bien. Después, dentro de seis meses, descubro un bug, lo corrijo, le pido al fabricante que me fabrique una nueva ROM y la que saco, agarro un martillo, la hago puré y coloco la nueva. A las dos semanas me doy cuenta que no, que compilé mal y que en realidad ahora el bug tengo en otro lado. Y entonces, bueno, compilo bien ahora, le mando al fabricante y agarro el martillo de vuelta.

Bien, no es muy económico, no es un método muy, digamos, escalable. Pensemos un fabricante de computadoras que vende miles o millones de máquinas, tienen que hacer eso. Además es una molestia, tienen que avisar a todos los usuarios, tráiganme la máquina porque tengo que desoldarle la ROM, o si no me quitan la ROM, ponerle otra. Entonces, los fabricantes de ROM siempre están atentos a las necesidades de sus usuarios. Dijeron, bueno, no, tener que fabricar La ROM de vuelta es un problema, porque además es un problema de stock. Yo supónganse que estoy en la línea de producción de IBM, por decir algo, y mandé traer 100.000 ROMs con tal versión del programa S, y cuando voy a la máquina 40.000 me doy cuenta que ya vendí 40.000 máquinas, ya las entregué, me doy cuenta que tengo que cambiar la versión porque hay un bug.

Aparte del problema de las 40.000, tengo que tirar 60.000, ya de una, ¿por qué tengo que reemplazarlas? Entonces, el primer ataque a la problemática esta que estamos planteando, que hicieron los fabricantes de ROMs, es justamente este. Es decir, bueno, en realidad, no vamos a fabricar la ROM cada vez. ¿Por qué no hacemos... Las PROM. ¿Las PROM qué son? Son una ROM programable. La P es de programable. Entonces, es una memoria, es una lectura programable. ¿Cómo hicieron esto?

Bueno, lo que hicieron fue que, de alguna manera, ¿se acuerdan del circuito como era de la ROM, que tenía las SANS, que hacían la selección del bit... Y tenían la entrada en cero o en uno. Bueno, lo que hicieron fue poner una especie de fusibles a uno o a cero. Y lo que hacían eran, los fusiles venían todos puestos, todos conectados, y mediante un procedimiento especial, a través de un circuito eléctrico especial que se llamaba programador de PROMS, Yo puedo, con un programita que maneja ese hardware, puedo quemar los fusibles. Entonces, quemando los fusibles, yo le cargo a la ROM un valor. Pero claro, una vez que quemé el fusible, se quemó, ya está, se abrió el circuito, entonces quedó conectado al otro.

Por ejemplo, si quemé el fusible del 1 quedó al 0 y si quemé el fusible del 0 quedó conectado al 1. Entonces la PROM

## 01:00:57 – 01:05:58

resolvió el problema de logística del stock. O sea, no me clavaba con las ROMs que todavía no había usado. Si tengo PROMs las programo antes de instalarlas y entonces las programo en el momento. El tema del control de inventario se resuelve. No me resuelve el problema de cuando encuentro que tengo que reemplazar una ROM, las viejas tengo que tirarlas. Entonces, los fabricantes de ROMs y de PROMs siguieron pensando y dijeron, ¿y por qué no hacemos la EPROM? ¿Qué es la EPROM?

Bueno, la E es de Elisable, que significa borrable en inglés. Entonces, la EPROM es una memoria de solo lectura programable borrable. Bien, ¿con qué se borra? ¿Con una goma así? No. Se borra de una manera bastante rara. Las EPROM son circuitos que son bastante identificables. Si uno ve una foto, en las notas tienen unas fotos de las EPROM, ¿Ustedes vieron cómo son los circuitos integrados? Son esas arañitas con patitas alrededor que básicamente son una especie de plástico o cerámica color oscuro, típicamente, negro, que tienen las patitas.

Pero es una superficie, digamos, oscura. Y, como decía, no se ve para adentro que tiene adentro el circuito. La CEPRON, sin embargo... Tiene una ventanita, tiene una parte transparente en la cápsula, donde si uno mira, ve adentro cómo es el integrado, o sea, ve lo que es el chip en sí. Lo que es el silicio que construye los transistores y todo. ¿Por qué tiene esa ventana, por qué tiene esa transparencia la CEPROMS? Porque el mecanismo de borrado... necesita tener accesible, desde el punto de vista visible, a la luz en particular, el circuito, la electrónica misma, los transistores.

¿Por qué? Porque las EPROMs utilizan una técnica para grabar que es distinta de las PROMs, o sea, no son fusibles. Las fusibles, o si se quieren, las fusibles son un poquito distintos. Son fusibles que se generan por una cierta reacción química que se produce en el circuito y que genera la conexión, digamos, al cero o al uno. Y se hace a través también de un programador especial, de un hardware especial, un software especial, que permite grabar la EPROM. Pero a diferencia de los fusibles de las PROMs, que una vez que están quemados no se pueden rearmar, los fusibles de la EPROM sí se pueden reconstruir.

Ese proceso químico que ocurre, electroquímico en realidad, es reversible. Pero ¿qué se precisa para que sea reversible el proceso electroquímico? Se precisa luz ultravioleta. Y entonces lo que yo hago es colocar la EPROM debajo de una lámpara ultravioleta durante 15 o 20 minutos y la EPROM quedó borrada. Todo su contenido se perdió. La coloco de vuelta en el programador y le cargo una nueva programación, le cargo un nuevo contenido. Y esta operación se puede repetir miles de veces o cientos o decenas de miles de veces. Entonces la EEPROM vino a resolver no solo el problema del inventario, porque las grabo en el momento que tengo que usarlas, sino que me permite reutilizar las EEPROM que ya tengo en las máquinas, las saco, las borro y las grabo de nuevo.

O sea que la actualización del software, de ese software especial que es el software inicial de la computadora, la puedo hacer. ¿No? Claro. Es un mecanismo un tanto engorroso. Decirle al usuario que capaz que tengo algunos miles de kilómetros de distancia, señor, mire, consigase primero un grabador de EEPROM, que sale 1500 dólares, no pasa nada, lo compra en cualquier lugar. Después, consigase una lámpara ultravioleta. Bueno, si no tiene lámpara ultravioleta, yo les enseño, compres una lámpara de

## 01:05:58 – 01:10:59

mercurio, esas grandotas, y con un hilo caliente le rompe el vidrio exterior sin romper la parte de adentro y se consigue una lámpara ultravioleta bastante intensa. Claro, usé lentes porque si no va a quedar como Julio Rigo, un poquito quemado. Y después de 20 minutos, lo ponen en el curvador de EEPROM y le carga este software que le está mandando y va a quedar la máquina así le va a quedar. No es muy elegante ese procedimiento. No es... Está bueno para producción, pero no para que el usuario directo se encargue de eso. Entonces, alguien dijo, bueno, es muy complejo el método de borrado de estas ROM, de estas EEPROMs.

¿Por qué no... creamos la EEPROM, también llamada E²PROM. La nueva E es de electrical. Entonces, la EEPROM es una memoria de solo lectura programable, borrable eléctricamente. Con lo cual, ahora, esa reacción electroquímica que se produce, que se requiere revertir, se puede hacer mediante impulsos eléctricos especiales, pero que pueden implementarse en el propio hardware de la EEPROM. Con lo cual, yo puedo embeber toda esta historia en el circuito principal de la computadora y lo puedo hacer, puedo...

borrar y grabar de nuevo la EEPROM a través de un software especial, pero que ya estás a nivel del sistema. O sea, no tengo que quitar la EEPROM, ponerla en la luz de otra boleta y toda esa historia. Se puede hacer directamente. Entonces, las EEPROM fueron, digamos... una apuesta a solucionar ese problema. Sin embargo, tuvieron un problema. No se podían construir, las primeras EEPROMs no eran muy grandes, con lo cual sí se usaban para guardar configuraciones, guardar parámetros de configuración de las, por ejemplo, de una computadora, de un terminal, de cualquier cosa.

Pero como que no se usó mucho para software en sí, porque además La configuración que tenían era complicada, se grababan bit a bit, en forma serial, una serie de características topológicas y técnicas que la hacían difícil de usar como memoria de programa, digamos. Además tenía un detalle. Ese proceso de borrado y grabación era excesivamente lento. ¿Cómo es que lo he dicho? Era muy lento, comparable a... los tiempos de una memoria electrónica. Si yo comparaba cuánto demoraba en leer una EEPROM y en borrarla, borrarla era muchísimo más lento que leerla.

Y a su vez leerla también era más lento que leer una ROM o leer una PROM o cualquier otra de esas tecnologías. Con lo cual, los fabricantes de EEPROM tuvieron que esforzarse un poco más para mejorar las características de velocidad especialmente de la EEPROM con lo cual llegaron a la FEEPROM o más conocida como FLASH EEPROM o directamente FLASH La F de FEEPROM es FLASH o FAST. Y bueno, entonces la FLASHEEPROM o FLASHEEPROM o directamente FLASH es una memoria de solo lectura que se puede borrar eléctricamente en forma rápida.

Esta Flash EEPROM es lo que se usa actualmente, tanto para almacenar los programas de arranque de las computadoras, como se usa en otra cosa que es bastante

## 01:10:59 – 01:16:04

común hoy. ¿En qué, por ejemplo? A nivel de computadoras. ¿Eh? En los pendrives, ¿no? En los discos de USB. ¿Y también en qué se usa? ¿En qué otros dispositivos se usan? En los celulares y en las tablets, o en general en todas las tabletas, la memoria donde va el sistema operativo no es un disco, sino que es una flash.

También hay hoy por hoy discos de estado sólido de varios cientos de gigas hechos con flash. Claro, son un poquito caros, ¿no? Pero son rápidos. Porque si bien la flash... sigue siendo lenta respecto a la memoria común, digamos, la memoria, después vamos a ver cómo se llama, la memoria, es mucho más rápido que un disco, porque el disco tiene mecánica, tiene componentes mecánicos, que el mundo de la física mecánica es siempre mucho más lento que el mundo de electrónica. Con lo cual, una memoria flash implementando un disco es muy rápido respecto a un disco mecánico.

Bien, ¿preguntas? ¿Qué? El método de borrado es, a ver, es parecido al de la EEPROM, simplemente que borra como grandes bloques. Entonces, es más rápido porque necesita menos impulsos eléctricos para lograr el cometido. Bueno, con esto estamos cerrando el tema memoria ROM. ¿Con el?

¿El file? El firmware. Ah, bien, el firmware. El firmware... Es un nombre... A ver, ¿cómo explicarlo? El firmware es software. ¿Cuál es la diferencia entre el software software y el firmware? A ver, normalmente lo que sucede con el firmware es que está pensado para ser muy estable, no ser tan cambiante como el software. Y para cumplir una función específica de un dispositivo. Por ejemplo, yo construyo una pequeña computadora que va a controlar el motor del auto.

Va a manejar la parte electrónica de las bujías, para que funcione a la perfección el sincronismo del motor y todo eso. Entonces lo hago con una CPU, lo hago con lo que se llama típicamente un microcontrolador, con elementos que me permiten manejar las válvulas, manejar el flujo de nafta, manejar el disparo de las bujías y cosas por el estilo. Y eso todo controlado por un software que está hecho específicamente para que esa computadora cumpla esa función. Ese software va cargado a una flash o una EEPROM, una cosa por el estilo, y a ese software se le llama firmware. También se llama para otro tipo de dispositivos, como puede ser, yo que sé, por ejemplo, un teléfono, un celular.

Un celular... Vamos a pensar en los celulares de antes, un poquito antiguos, no los smartphones, sino los celulares comunes. Para cumplir la función del celular y para mandar mensajes de texto y todo lo demás, tienen que cumplir funciones de conexión a la red, de decodificar o de comprimir y descomprimir el flujo digital de la voz y todo eso. Y eso lo hacen con un software que reside en una memoria permanente, tipo Flash o tipo EEPROM o cosas por el estilo, que está dentro del celular. Eso es firmware. El tema es que hoy por hoy se ha complicado un poco a qué se llama firmware porque hoy por hoy un celular tiene un Android que es un sistema operativo que es el mismo casi que el que se puede cargar en la computadora.

Entonces la frontera entre firmware y software y además como buen sistema operativo tiene un nivel de actualización mucho más seguido y mucho más fuerte y con

## 01:16:04 – 01:21:05

muchos más impactos que el firmware tradicional. Entonces la frontera se está poniendo un poquito complicada de definir en el día de hoy. Pero más o menos por ahí viene la idea. Por ejemplo, hoy el Android de un celular va en una flash. Tenés una flash de 4 gigas, ponele, y ahí cargas el celular completo, con las aplicaciones, con toda la historia. Y también guardás las fotos y haces todo en esa flash. Como si fuera un disco. ¿No? Y si pensamos que las computadoras de la década de 60 tenían un disco de 5 megas y hoy en tu celular tenés un disco de 4 gigas, obviamente estamos hablando de cosas que antes con 5 megas corres el sistema operativo y ahora también con 4 gigas.

Es firmware, es software. Bueno, esta es una discusión bastante ya complicada. ¿Preguntas? ¿Preguntas? Bueno, si no hay preguntas, terminamos con esto, el tema de circuitos combinatorios. Y vamos a comenzar a revisar otro tema que son los circuitos secuenciales. Vamos a entrar entonces a analizar otra familia distinta de circuitos, a los combinatorios me refiero, que son los circuitos secuenciales. La característica principal de los circuitos secuenciales es que, a diferencia de los circuitos combinatorios, la salida actual de un circuito secuencial, el valor actual de la salida, el estado actual de la salida del circuito secuencial, no depende solamente del valor actual de las entradas del circuito.

Después vamos a profundizar en el tema, pero para ir adelantando vamos a decir que los circuitos secuenciales tienen memoria. O sea, tienen capacidad de reaccionar no sólo al momento actual, sino a lo que pasó antes. Son capaces de recordar qué hubo en sus entradas antes del momento actual y su salida va a depender De alguna forma de eso. Otra forma de decir lo mismo es que el valor actual de la salida de un circuito secuencial depende del valor actual de las entradas y del tiempo. O sea, del instante del tiempo en que esté considerando ese valor actual de las entradas.

Es decir, estamos introduciendo, a diferencia del circuito combinatorio, la variable tiempo acá, la variable historia, lo que pasó antes. Para comenzar a realizar los circuitos secuenciales, vamos a comenzar con el más básico de los circuitos secuenciales, los que se llaman flip-flops. Bien, vamos a analizar el comportamiento de este circuito. Bien. Entonces, armo este circuito con dos compuertas NOR de dos entradas cada una, interconectadas de esa manera.

El circuito tiene dos entradas, que le llamé por ahora R y S porque se me ocurrió. Tiene dos salidas, que le llamé Q y Q barra porque se me ocurrió.

## 01:21:06 – 01:26:12

Y entonces, el NOR de arriba tiene como entrada R y además tiene como entrada la salida de la otra NOR. Y el NOR de abajo tiene como entrada S y la salida de la NOR de arriba. Bien. ¿Está claro el dibujo? Pregunta. Pregunta. ¿Qué tiene de llamativo, qué es lo que le llama la atención de este circuito? ¿Qué? La entrada depende de la salida.

Bien. ¿A qué llamás entrada? Si yo miro esto como circuito así, la entrada del circuito que es R y S no depende de la salida. ¿Por ahí viene? Por ahí viene, pero no le estás expresando del todo correctamente. ¿Por ahí viene? Sí, está bien. A ver, eso puede ser un efecto. Pero ya me estás adelantando el nombre de la película y no quiero. Los circuitos que estábamos diseñando y construyendo hasta ahora, ¿qué características tenían en cuanto al viaje de las señales en el circuito, la propagación de las señales en el circuito?

siempre iban hacia un lado, siempre iban, en la forma que lo dibujábamos, de izquierda a derecha. Siempre avanzaban hacia la salida. Este circuito no tiene esa característica. Porque, por ejemplo, cuando la R avanza hacia la salida Q, a su vez... Este avanza también y se puede decir R avanza hacia Q y hacia Q barra, pero Q barra va como para atrás a incidir de vuelta sobre Q. ¿No? O sea, no hay una única dirección hacia la derecha, digamos, en la propagación de las señales. Hay lo que se llama una realimentación.

Va hacia atrás en el circuito y vuelve a incidir en el mismo. ¿Perdón? Cuando apenas comienza el circuito... Bueno, ahora vamos a ver qué pasa con el circuito este. Pero a ver, por ahora quedémonos con que hay algo raro. Lo raro y novedoso respecto al circuito que estamos acostumbrados a ver es esta conexión así, que queda como un bucle. O sea, voy de acá para acá, de acá vuelvo para acá, vuelvo para acá. Esto incide sobre esto, que incide sobre esto, que incide sobre esto, que incide sobre esto, que incide... Queda como en un loop.

Eso no pasaba antes. La incidencia era lineal. Yo iba al mismo lado y después de atravesar todos los niveles de comporta que hubieran, llego a impactar en la salida. Listo. Pero acá la salida me vuelve a entrar en una parte del medio del circuito y vuelve a incidir en la salida. Se me complicó. Bueno, ahora vamos a ver. Sí.

Bueno, ¿por qué estamos todos preocupados por el primer instante? Estamos todos preocupados por el Big Bang. Yo sé que saber cómo comenzó todo es muy importante, pero aflojemos un poco. Normalmente, los circuitos siempre son muy difíciles de analizar en el primer instante. Siempre conviene analizarlos en el régimen y después tratar de ver qué pasa al principio. Bueno. En principio, yo que vengo de hacer circuitos combinatorios, diría, bueno, tengo este circuito, para mí es una caja negra, dice R, dice S,

## 01:26:13 – 01:31:12

dice Q, dice Q barra. Para terminar de especificar este circuito, ¿qué tendría que hacer? La tabla de verdad. Entonces vamos a intentar hacer una tabla de verdad de esto. Entonces, vamos a hacer una tabla de verdad. Por ahora vamos a dejar el caso 0-0. Háganme un caso, el 0-0 es complicado. Vamos a empezar con 0-1. Vamos a suponer que la entrada R está en 0 y la entrada S está en 1. Bien, vamos a analizar en qué está Q y QR. Por ejemplo, como S es 1...

¿Cuánto vale Q barra? 0. ¿Por qué? Porque 1 OR, no me importa cuánto es el resto, 1 OR cualquier cosa da 1, y negado da 0. Entonces, Q barra da 0. Perfecto. Como R vale 0... Bueno, como R vale 0, acá hay un 0. ¿Y qué hay acá? Hay un 0 porque QR es 0.

Entonces 0 por 0 da 0. Negado da 1. Bárbaro. Como esto es 1, ¿no? O sea, esto es 1. Esto es 1 por 1, da 0, ya habíamos dicho. Da Z, está bárbaro. Excelente. Por ahora venimos como siempre, ¿no? Tala de verdad. Bueno, si R es 1 y S vale 0, ¿qué sucede? Y bueno, vamos a ver, como R es 1, el de arriba, 1, or cualquier cosa, me da 1, negado da 0, Q vale 0.

Y como este tiene 0 de la S y 0 del Q, 0 por 0 da 0, negado da 1. De vuelta, el de arriba quedó 1 por la R, 1 por el Q barra, me da 1, negado da 0. Fantástico. Tengo 2 de las 4 entradas de la tabla de verdad prontas. Bien, vamos a atacar entonces ahora 0, 0. Si ambas entradas son 0, ¿cuánto vale Q y cuánto vale Q barra? Desde el punto de vista combinatorio. Si yo intentara analizar esto combinatoriamente, ¿qué problema me encuentro? A ver, razonemos.

Este está en cero y este está en cero. ¿No? Entonces, por ahora no sé cuánto vale la salida de esta y tampoco sé cuánto vale la salida de esta. Y bueno, lo que sí sé, por suerte en el mundo binario, es que la salida de esta o vale cero o vale uno. ¿No? Lo mismo que esto. Supongamos que la salida Q barra es 1. Entonces, como Q barra es 1, 1 or 0 da 1. Y por tanto, ¿Q cuánto vale?

0. Si Q vale 0, 0 or 0 me da 0, que negado me da 1, que es lo que yo dije que valía Q barra. Bárbaro. Ponemos 0, 1. Al revés. A ver. Al revés, decimos que Q vale 1. Como Q vale 1, entonces 1 or 0 da 1, que negado da 0. Q barra vale 0, bárbaro. Y 0 or 0 da 0, que negado da 1.

Q1, Q barra 0. Fue lo que dijimos, ¿no? No, dijimos 0, 1. Y ahora 1, 0.

## 01:31:16 – 01:36:16

Bueno, sí, definitivamente es un circuito raro este, ¿no? Porque hay dos situaciones que dan bien. Hay dos hipótesis que hice y las dos me dieron, coherentemente. Las dos llegué a una situación estable. Ahora, ¿cuál de las dos es? Y así con esta información que tengo en este momento... No pudo afirmar cuál de las dos es. Para poder decir cuál de las dos es, ¿qué necesito? Necesito lo que dijo el compañero hace un rato. Necesito saber qué había pasado antes. Entonces, fíjense.

Si antes yo tenía 0, 1... Si antes estaba 0, 1. ¿En qué valor estaba Q y Q barra? 0, 1 estaban en 1, 0. ¿No? Si yo bajo el S a 0, voy a la posición 0, 0. ¿Y Q y Q barra qué tienen? Tienen 1, 0. Tienen exactamente lo mismo que tenían antes. ¿No?

Si ahora es al revés, yo tengo 1, 0. Yo tengo R en 1, S en 0. ¿Cómo está Q y cómo está Q barra? 0, 1. Si yo ahora bajo el R a 0, ¿cómo queda Q y Q barra? 0, 1. Entonces... ¿Qué es lo que yo puedo decir de esta tabla de verdad? Lo primero que yo puedo decir de la tabla de verdad es que de acuerdo al razonamiento que hicimos previamente, no es posible hacer una tabla de verdad en el instante actual.

Porque la tabla de verdad intelectual conduce a dos situaciones posibles, pero no puedo determinarlas. Entonces tengo que cambiar y tengo que hacer una tabla de verdad que dependa del tiempo. Y lo que sabemos ahora es que en función de lo que había antes, en R o en S, ahora en Q va a haber que... va a haber lo mismo que había antes. Entonces, yo lo que puedo decir es que Qn más 1 o Qn más 1 ¿Qué es igual? Es igual a lo que había en Qn con Q barra n. O sea, Cuando las entradas son simultáneamente cero, lo que va a suceder es que la salida de ese circuito va a ser igual en el instante siguiente, va a ser la misma que la que hay en el instante actual.

O si quieren verlo al revés, la actual es la misma que había antes. N y N más 1 significan instantes del tiempo. Entonces, esta tabla de verdad, como es un circuito que depende del tiempo, va a ser una tabla de verdad con tiempo. Bien, está bien, pero hasta ahora entonces, resolvimos el problema del 0,1, resolvimos el problema del 1,0, resolvimos el problema del 0,0. ¿Qué nos queda? Para completar la tabla de verdad, nos queda resolver el problema del 1,1. Si las dos entradas fueron 1, ¿cuáles serían las salidas? Las salidas, en principio, desde el punto de vista lógico, es fácil verlo. Si la entrada esta está en 1, 1 or cualquier cosa da 1, que negado da 0.

## 01:36:17 – 01:41:16

Y si este a veces es 1, 1 cualquier cosa da 1, que negado da 0. Las dos salidas dan 0. Bien. Eso parece lógico, sin embargo tiene un inconveniente. ¿Qué? ¿Qué? A ver, primero, por algo le puse Q y Q barra a la salida del circuito, no fue algo casual. ¿Por qué imaginan ustedes que le puse Q y Q barra? Y porque van a tender uno a ser el complemento del otro. Cuando R y S valen 0 a ambos, como conservan el valor...

Si el valor ya venía uno complemento de otro, sigue siendo uno complemento de otro. Cuando el caso es R igual 0 es igual 1, se cumple que Q es el complemento de Q barra. Y cuando R es igual 1 y S es igual 0, también se cumple que Q es el complemento de Q barra. El único caso en que no se cumpliría esta propiedad es en el caso 0, 0. Con lo cual, por lo menos se tiene que poner una alarma amarilla. Acá pasa algo raro. Bueno, capaz que lo raro es que le erre el nombrar Q y Q barra a esas salidas, ¿no? Podría ser la explicación más sencilla. Sin embargo, ¿cuál es el tema? Esta situación R igual 1, S igual 1, es una situación complicada.

¿Por qué? ¿Por qué? Por lo siguiente, supóngase que estoy en R igual 1, S igual 1 y a continuación paso los dos a cero. Estoy R igual 1, S igual 1 y ahora paso los dos a cero. ¿Qué valor tiene Q y Q barra? 1, 1. 1, 1 propuesta compañera. ¿Por qué? A ver. r igual 0, qr igual 1, me dijiste 1, 1, ¿no?

qr igual 1, 1 over 0 da 1, negado da 0. ¿Qué? 0, 0 para vos. O sea, si R es 0 y S es 0, 0, 0. Acabamos de ver que no. ¿No? R igual 0. Y vos querés que Q barra sea 0. Está bien. Q barra igual 0. 0 or 0 da 0.

Negado da 1. O sea que... Si los dos R y S son 0 y Q barra es 0, el otro es 1. Hay una propiedad básica que es, si R igual 0 y S igual 0... Q es el negado de Q barra. No tiene otra forma de ser. Porque si yo supongo que este es 1, este termina en 0. Y yo supongo que este es 0, este termina en 1. Para que sea consistente. Si los dos son 0. Ahora, cuando los dos R y S son 1, las dos salidas son 0 a la vez.

Vuelvo a hacer la pregunta. Cuando yo bajo a 0 simultáneamente ambas entradas, ¿qué valor tiene Q y Q barra? 0, 0. Acabamos de ver que es imposible. ¿No? A ver, volvamos porque se ve que no quedó claro. Si R es 0 y S es 0, hay solamente dos posibilidades. Que Q barra sea 0... Y entonces, 0 or 0 da 0 y Q es 1.

## 01:41:18 – 01:46:18

Y como Q es 1, ¿no? 1 or 0 da 1, que negado da 0. Eso es consistente. La otra posibilidad es que Q barra sea 1. Con lo cual, este da... No, ya lo hice, ¿no? Que Q barra sea 0. ¿Cuál dice? En definitiva, una es esta. Y la otra es esta. Si R es 0 y S es 0, las únicas dos alternativas son esas. No hay forma que de otra cosa.

Cuando las dos entradas son 0. Entonces, a ver. No me digan 1, 1, no me digan 0, 0. No valen. Vuelvo a hacer la pregunta. Cuando paso de 1, 1, entradas R y S en 1, cuyas salidas me dan... Cero, cero. Las paso a la vez a cero. ¿Cuál es la de valor de salidas? ¿Por qué la de abajo? ¿Y si lo dibujamos así?

Allá, en el fondo. ¿Oscilando los valores entre cuáles? ¿De Q? No. No podés bajar simultáneo. ¿Qué querés decir con eso? Está bien por ahí. Exacto. Hay dos respuestas a esta pregunta mía. La primera respuesta es algo que se ve que a ustedes les cuesta aceptar. Es no sé.

Sí, no sé. ¿Cuál es el valor de Q y Q barra cuando pasan las dos a cero? No sé, no sé. ¿Cuál es? Hay dos posibles. Tira una moneda y, no sé, elegimos. ¿Por qué será 1, 0 u 0, 1? Y yo qué sé, no hay ninguna razón lógica que dé una respuesta a la pregunta. ¿Entonces va a ser el azar la respuesta? No, tampoco es el azar.

La respuesta es lo que dice la compañera. Ustedes se acuerdan que yo les dije, en el mundo real, en el mundo físico, nada es instantáneo. En el mundo físico también ocurre que nada es simultáneo, estrictamente simultáneo. Entonces, por cualquier razón... que tenía que ver con el grosor de los cables, con el tamaño de los transistores que uso, con alguna contaminación que tuvo el cobre que usé para unir las compuertas, cualquier cosa, una de las dos entradas ROS va a bajar a cero antes que la otra.

Entonces, ¿qué va a suceder? Por un instante... El circuito va a pasar o por esta situación 1-0 o por esta situación 0-1. Y luego va a llegar a la situación 0-0. Entonces no va a ser 1-1-0-0, sino que va a ser 1-1-0-1-0-0 o 1-1-1-0-0-0. Va a haber un paso intermedio durante... una fracción de tiempo muy pequeño, pero esa fracción de tiempo muy pequeño va a permitir acomodar el circuito a una situación consistente. Bien, no sabes, o sea, ¿qué quiere decir con esto? El circuito sigue siendo determinista. Si vos conocías todos los detalles electrónicos del circuito, podrías saberlo.

El problema es que vos no sabés todos esos detalles. Entonces, la respuesta es, no sé, está indeterminado. Y claro, hay un problema acá. Yo no puedo permitir que un circuito se me comporte de forma indeterminada. Con lo cual, lo que sucede en estos es que yo voy a prohibir este caso. El free-flop RS así, este es el clásico, el más... básico de flip-flop R-S, no acepta entradas 1 simultáneamente. O dicho de otra manera, si yo hago eso, no puedo decir que volverá a tener salida.

## 01:46:20 – 01:51:19

No puedo determinar la salida. Entonces, el fabricante, o la teoría, me dice, no uses entradas R igual 1, S igual 1 en un flip-flop R-S. ¿Se entendió esto? ¿Sí? Entonces, la tabla de verdad en realidad se escribe así. Se escribe R, S, Q, N más 1. 0, 0, 0, 1, 1, 0, 1, 1. Es Q, N. Es R, Z, es 0. Perdón, es Z.

Es 1, 0 y nos acepta. Sí. Sí. Bien. Bien. Muy bien. Volvamos al problema del principio. Ahora sí podemos estudiar el Big Bang de los circuitos flip-flops. El compañero pregunta, ¿qué pasa cuando los dos, cuando se enciende esto, que es la energía, y si fuera en ese momento R y S igual cero? El compañero pregunta, bueno, ¿y qué valor va a tener Q?

¿Cuál es la respuesta? No sabemos. Exacto. En realidad, nuevamente, la respuesta es, ¿está determinado? Sí. O sea, no es aleatorio, no es randómico. O sea, está determinado. ¿Qué lo va a determinar? Y lo va a determinar las características físicas del circuito. Características que yo desconozco a este nivel. O sea, por ejemplo, si me pongo a estudiar y ver con mi geocopio electrónico todo, capaz que puedo llegar a decir...

cuál va a ser la situación. Pero la respuesta es, no está determinado. Si yo coloco R igual S igual 0 al principio, no está determinado en qué valor arranca. Bien, ¿preguntas? ¿De dónde vienen R y S? Vienen del inglés. ¿Y por qué? ¿Por qué? R y por qué S. La S, ¿qué es? SET.

Y la R es RESET. SET porque la S lo coloca a 1. Y RESET porque la R lo coloca a 0. Este entonces es lo que se conoce como flip-flop RS. Bien. El flip flop RS, así como viene, así como está planteado, tiene ese inconveniente del 1-1, que es peligroso. Porque en realidad, si yo no puedo controlar exactamente la evolución de los valores de las funciones booleanas que están en el resto del circuito, que van a generarme el R y generarme el S, Y capaz que en algún momento pasen por el 1-1.

¿Se acuerdan del problema de la propagación, de los distintos niveles, de los retardos de compuerta y todo eso? Entonces, esto puede ser un problema si yo quiero usar esta versión del free-flop RS.

## 01:51:20 – 01:56:18

¿Cómo arreglábamos eso? ¿Cómo dijimos que podíamos atacar el problema de esos valores intermedios inconsistentes que nos puede dar un circuito lógico combinatorio? cuando tengo puertas con retardo y caminos distintos y todo eso. ¿Cómo lo arreglábamos? ¿Qué usábamos para obviarnos ese problema? Una variable de control. Una variable de control. Un reloj. Exactamente. Algo que... dijera cuándo yo iba a considerar las entradas, las salidas y demás.

O sea, un clock. Entonces, vamos a ver cómo construiríamos un flip-flop RS sincrónico. Para realizar el sincronismo hay dos formas básicas de hacer el sincronismo. Lo que se llama sincronismo por nivel y sincronismo por flanco. ¿Qué es el sincronismo por nivel? El sincronismo por nivel lo que hace es considerar que las señales de entrada y de salida son válidas, en particular las de entrada, mientras el clock esté en 1. O sea, si la entrada del reloj está en 1, el resto de las entradas son válidas.

Y hay que computar la función. Hay que propagar el resultado hacia las salidas. El sincronismo por flanco lo que dice es que las entradas son válidas solamente en la transición de 0 a 1 del reloj. Solo en ese instante del tiempo. Mejor dicho, en cada transición, porque como es periódico el reloj, cada vez que el reloj cambia de 0 a 1 es en ese momento en que las entradas son válidas y es necesario... hacer el cálculo ¿si?

entonces cuando hablo de un flip flop RS sincrónico en realidad debería hablar de dos variantes un flip flop RS con sincronismo por nivel o un flip flop RS con sincronismo por flanco Cuando es un sincronismo por nivel, muchas veces lo que se habla no es de sincronismo por nivel, sino de un flip-flop con habilitación, con una entrada de habilitación. Que básicamente consiste en hacer lo siguiente. A este flip-flop, que ya vimos cómo se hace... Le agrego dos ANDS en la entrada de las NOR y a esas ANDS es donde le coloco las entradas R y S. Y la otra entrada de esas ANDS es una entrada adicional llamada G, que es la entrada de reloj o la entrada de habilitación.

Ahí voy a colocar el reloj de sincronismo. Entonces, ¿qué va a suceder? Si G vale 0, si la entrada de habitación está en 0, ¿qué va a pasar con el free-flop? Y las dos salidas de estas AND van a estar en 0, entonces el free-flop va a estar en qué modo?

## 01:56:21 – 02:01:22

Va a estar en el modo, me acuerdo de lo último que hice, me acuerdo del último set o reset, me acuerdo del anterior. Voy a estar en el caso 00QN. Qn más 1 es Qn. Si G está en 1, Qn más 1 va a depender de R y S y Qn. Si R y S están en 0, se da Qn. Si R está en 0 y S en 1, se da 1. Si R está en 1, S en igual 0, está en 0. Entonces, ¿cómo se usa un flip-flop de estas características? Se coloca el valor de R y de S que yo quiero, que no sean 1, 1.

Y una vez que están estables el valor de R y de S, paso el G a 1. Ahí el free flop cambia o no. Y luego paso el G a 0 y el free flop mantiene ese valor. Entonces, con esta entrada yo lo que puedo hacer es hacer que el free-flop reaccione a las entradas R y S cuando yo quiero y no cuando las R y S estén cambiando todavía en forma inestable. ¿Ok? ¿Se entendió? Por ahora no vamos a ver, después vamos a explicarlo, cómo es un R y S con flanco.

Cómo se hace. Por ahora quedémonos en que esto es así. Los símbolos que se usan típicamente son R, G, S, Q, Q barra, este es por nivel. Y cuando es por flanco, la entrada se llama clock habitualmente y tiene este triangulito. Justamente para decir que es una entrada que reacciona al flanco. Que no es una entrada que reacciona al estado de nivel, o sea, al valor, sino a la transición, al cambio de 0 a 1.

Vamos a ver ahora otro flip-flop. El flip-flop D. El flip-flop D se construye así. Vamos a tomar un flip-flop. Normalmente los de esos ponen flanco, ¿no? Vamos a tomar uno de estos por flanco. tomo un flip flop RS sincrónico por flanco y le conecto la entrada D del flip-flop que estoy creando, directo a la entrada S, y esa entrada D negada a la entrada R.

¿Cuál es la tabla de verdad de este flip-flop así construido? Cuando DN vale 0 y cuando DN vale 1, ¿cuánto vale el Q en el instante

## 02:01:22 – 02:06:23

siguiente? Cero. Uno. Bien. Acá hay algo medio raro. Habría que explicarlo, ¿no? Porque ustedes dicen, bueno, pero eso es casi un cable. ¿No? De cero, Q es cero. De es uno, Q es uno. La identidad.

No, no es la identidad. ¿Por qué no es la identidad? porque son instantes de tiempo distintos. Y vamos a ver bien cómo es esto. Si acá ponemos el clock, el clock va a ser una onda cuadrada así. Y nosotros dijimos que importa... ...los momentos en que transiciona de 0 a 1. Entonces... ...esto de acá... ...es el instante n... ...y esto de acá...

...es el instante n más 1... Entonces lo que me está diciendo esta ecuación, en principio, es que el valor de la salida en este tiempo, durante este tiempo, es igual al valor de la entrada en este tiempo. Lo cual es cierto, aunque no estrictamente cierto. En realidad... el valor de la salida en N más 1, sí va a ser uno solo y va a ser el mismo durante todo N más 1, pero va a ser igual al valor que tenía la entrada D en qué parte del ciclo de reloj N.

El que está bien pegado acá. O sea, el que está apenas antes de que el reloj cambie. Estrictamente hablando es el que ocurre en el momento del cambio. Por supuesto que es, digamos, para que el cambio se pueda hacer bien, el valor de entrada tiene que estar estable un cierto tiempo antes que ocurra el cambio de reloj, si no, no lo toma. Pero en realidad D podría haber variado varias veces acá y si queda estable un cierto tiempo que está determinado por características técnicas de tiempo del circuito, mientras no cambia ese tiempo que necesita el circuito para reaccionar correctamente, está bien, no importa qué pasó antes, importa ese tiempo.

Pero para complicarla, supongamos que el D no cambió acá. O que si cambió, cambió un poquito acá al principio y después se estabilizó y quedó fijo. Entonces, la salida Q en este pedido de tiempo, acá, vale lo que el D valía acá. Por eso es que esta tabla de verdad no es la función de identidad. Porque una columna está evaluada en n más 1 y la otra en n. Entonces, lo que termina siendo este circuito es recordar la entrada, el valor de la entrada d en el momento en que el reloj hizo el flank. Y después hasta el próximo flanco no cambia. Está estable.

Y si no hay otro flanco, después apago el reloj de alguna forma, no hay más cambios.

## 02:06:23 – 02:11:23

Quedó con ese valor. ¿Ok? ¿Quedó claro el flip-flop tipo D? ¿Sí? ¿A qué se parece un flip-flop tipo D? ¿Para qué ustedes usarían un Photoshop tipo D? Si ustedes tuvieran que describir en palabras lo que hace el Photoshop tipo D. El lenguaje natural. Guardar información. Para ser más preciso... Porque guardar información estoy de acuerdo, pero es algo bastante genérico, ¿no?

¿Qué? Estado. Memoria. Pero pensemos más que como característica, digamos, como acción. El compañero dijo guardar información. Yo le dije, está bien, guardar información es correcto, pero es muy amplio ese concepto. Tratemos de precisar la acción. Sí, primeramente, usemos un verbo, ¿no? Recordar. Recordar, ¿qué? Un bit.

Un bit, exactamente. Un flip-flop tipo D lo que hace es recordar un bit. Por ahora lo recuerda durante un ciclo de reloj. Después vamos a ver cómo podemos extender eso para que sea durante la cantidad de ciclos que lo quiera. Pero tenemos algo que recuerda un bit. Eso, efectivamente, es una unidad básica de almacenamiento de información. El bit es una unidad básica para guardar información que constituye el principio de funcionamiento de las memorias. Entonces, el filtro tipo D es la base constructiva de las memorias. ¿De acuerdo? Y acá sí que es memoria, porque yo puedo grabarla, yo puedo cambiarla.

No es una ROM que una vez que la fabriqué quedó igual. Acá... Le presento una nueva entrada, muevo el reloj, paf, lo guardo. Presento una nueva entrada, flanco el reloj, guardé, evalué eso. ¿OK? Bien, y para terminar por el día de hoy, vamos a ver un último ejemplo. Que es el flip-flop tipo T. El frijol tipo T se representa por este símbolo. Y su tabla de verdad es así. Si la entrada es 0, el valor siguiente de la salida es el mismo que había antes.

Bueno, cuando la entrada es 0, realmente es un circuito bastante aburrido este, ¿no? No hace nada. Ahora, cuando la entrada es 1, el valor de la salida en el instante siguiente... es el complemento del que tenía la salida ahora. Entonces, si yo pongo a 1 un free drop tipo T, ¿qué tengo la salida? La dejo en 1, la pongo a 1 fijo. ¿Qué tengo en la salida? Y yo la alimento con un clock, una onda así.

¿Qué tengo en la salida?

## 02:11:33 – 02:14:29

Y en cada flanco del reloj, ¿qué va a hacer? Va a pasar de 1 a 0, en el siguiente flanco pasa de 0 a 1, en el siguiente flanco pasa de 1 a 0, en el siguiente flanco pasa de 0 a 1. Si yo miro esa salida, ¿qué tengo? Es una onda cuadrada. ¿Y esa onda cuadrada qué frecuencia tiene respecto al reloj? No. No. Si yo acá dibujo la salida del T en ese caso, ¿no? Aquel Q. Supongamos que estuviera en 1.

El doble. Bien. Acá pasó a 0. Siguió en 0. ¿Hasta dónde? Hasta acá que pasó a 1. Siguió acá, hasta acá que pasó a 0 y así. Entonces, cuando este hizo ya un ciclo completo, este recién hizo medio ciclo. Entonces... La frecuencia del reloj es el doble de la frecuencia de la salida del flip-flop tipo T. Lo que quiere decir que el flip-flop tipo T es la mitad del otro.

Acá dijimos, tanto para el flip-flop tipo T como para el flip-flop tipo D, dimos las tablas de verdad. En los flip-flops también es frecuente escribir lo que llaman las ecuaciones del flip-flop. La ecuación del flip-flop es, de alguna forma, escribir... La tabla de verdad en la forma algebraica. ¿No? Bueno, la ecuación del... Perdón. La ecuación del fiflo tipo D es muy sencilla. Qn más 1.

¿A qué expresión es igual? En función de la entrada D. Y bueno, viendo esto es d sub n, ¿no? Esta es la ecuación del free-flop tipo D. Y la ecuación del free-flop tipo T. Qn más 1. ¿A qué es igual? Mirando la tabla de verdad, ¿cómo puedo escribir una expresión algebraica que implemente esa tabla de verdad? T techo QN más T QN negado. Esta es la ecuación del flip-flop tipo T.

¿Preguntas? Nos vemos el lunes.
