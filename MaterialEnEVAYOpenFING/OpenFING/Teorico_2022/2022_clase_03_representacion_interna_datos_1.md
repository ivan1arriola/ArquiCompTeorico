---
id: "T02_2022_clase_03_representacion_interna_datos_1"
curso: "Arquitectura de Computadoras"
categoria: "por_tema"
tema_codigo: "T02"
tema: "Representación de datos y codificación"
tipo: "teorico_2022"
anio: 2022
numero: 3
titulo: "Clase 03: Representación interna de datos I"
duracion: "02:10:11"
fragmentos: 26
subtitulos: 1765
palabras: 12521
fuente_vtt: "OpenFING/Teorico_2022/vtt_originales/2022_clase_03_representacion_interna_datos_1.vtt"
archivo_jsonl: "OpenFING/Teorico_2022/2022_clase_03_representacion_interna_datos_1_fragmentos.jsonl"
fuente_drive: "https://drive.google.com/file/d/10-RcU2m_HZY1bSyb8QPEoMJDwO8LVBMh/view"
---

# Clase 03: Representación interna de datos I (2022)

- **Tema:** T02 — Representación de datos y codificación
- **Tipo:** Clase teórica (2022) | **Año:** 2022 | **Duración:** `02:10:11` | **Fragmentos:** 26 | **Palabras:** 12521
- **VTT original:** `OpenFING/Teorico_2022/vtt_originales/2022_clase_03_representacion_interna_datos_1.vtt` | **JSONL RAG:** `OpenFING/Teorico_2022/2022_clase_03_representacion_interna_datos_1_fragmentos.jsonl`

> **Nota para agentes de IA:** Transcripción automática depurada en párrafos sin invención ni corrección académica del texto hablado. Contrastar términos técnicos contra `02_Apuntes_Teoricos/` y citar `id` + marca temporal.

## Índice de bloques (5 min)

| Bloque | Rango | Palabras | Inicio texto |
|---:|---|---:|---|
| `p001` | `00:00:01 – 00:05:00` | 503 | Buenas noches. Bueno, como les adelantamos la clase pasada, hoy vamos a ver... |
| `p002` | `00:05:02 – 00:10:03` | 488 | Vamos a ver un poco más adelante en esta clase que son cosas que se parecen... |
| `p003` | `00:10:04 – 00:15:04` | 468 | Siempre hace lo mismo. Siempre hace las mismas operaciones binarias en su h... |
| `p004` | `00:15:04 – 00:20:07` | 543 | Por ejemplo, nosotros tenemos la enie, el español tiene la enie, que no es.... |
| `p005` | `00:20:08 – 00:25:07` | 503 | las primeras impresoras, le hicieron el mismo concepto, como que tuvieran u... |
| `p006` | `00:25:11 – 00:30:12` | 475 | Y entonces esta tabla lo que tiene ahí adentro es el carácter impreso que r... |
| `p007` | `00:30:12 – 00:35:12` | 529 | Y ese bit queda en cero. Cuando estoy hablando de código ASCII, ASCII puro,... |
| `p008` | `00:35:12 – 00:40:17` | 560 | Y en particular, cuando surgió el PC de IBM, IBM dijo, bueno, ¿qué hacemos ... |
| `p009` | `00:40:17 – 00:45:18` | 504 | caracteres que en este caso, al igual que este tenía 8 bits, este también t... |
| `p010` | `00:45:19 – 00:50:19` | 481 | en esos lenguajes silábicos o lenguajes de tipo ideograma son mucho más que... |
| `p011` | `00:50:19 – 00:55:05` | 450 | inglés. Después tiene para el español, tiene para los idiomas más extraños ... |
| `p012` | `00:55:38 – 01:00:36` | 434 | que es el tipo string. El tipo string o tipo cadena de caracteres es un tip... |
| `p013` | `01:00:38 – 01:05:44` | 495 | la misma, entre comillas, porque vamos a ver algunos detalles, la misma que... |
| `p014` | `01:05:44 – 01:10:45` | 583 | presentados? Sí, depende del codificador en realidad, ¿no? Dependerá del co... |
| `p015` | `01:10:45 – 01:15:47` | 522 | Y no importa la base. Y acá lo que estoy trabajando son con representacione... |
| `p016` | `01:15:49 – 01:20:50` | 448 | ¿Qué diría acá? Porque acá no tengo nada. 1 más 0 más 0 me da 1. El problem... |
| `p017` | `01:20:50 – 01:25:50` | 402 | más el módulo de n en base 2. Capaz que quede un poco complicado decirlo. ¿... |
| `p018` | `01:25:50 – 01:30:50` | 439 | Me da 1. 0, 0, 1. Me quedo con 4 bits. ¿Qué me dio? El 2. No menos 2. El po... |
| `p019` | `01:30:51 – 01:35:51` | 464 | el desplazamiento. ¿Cuál es el más negativo? Capaz que es más fácil ahora e... |
| `p020` | `01:35:52 – 01:40:58` | 460 | O sea, un 0 seguido de todos 1. En cambio, el 2 a la n menos 1 es un 1 segu... |
| `p021` | `01:40:58 – 01:45:58` | 431 | ¿Sí? Bien. Bueno. Sí. Sí. Estamos viendo acá, supongamos que quiero sumar, ... |
| `p022` | `01:46:01 – 01:51:01` | 415 | Vamos a ver algún otro ejemplo. Vamos a ver, no sé, por ejemplo, el 0001 co... |
| `p023` | `01:51:04 – 01:56:04` | 313 | expresión en base 2. Y si es negativo, se representa por la expresión en ba... |
| `p024` | `01:56:04 – 02:01:08` | 606 | ¿Y qué pasa con el 1, 0, 0, 0? Que es el 8, ¿no? ¿Cuál es el complemento a ... |
| `p025` | `02:01:08 – 02:06:09` | 492 | Me da 1. Ah. 1, 1, 0, 1, 1. Esta cosa. No, no. Perdón. Me tengo que quedar ... |
| `p026` | `02:06:10 – 02:10:11` | 513 | lo que el compañero describió como el, ¿cómo dijiste? ¿El círculo? No, no, ... |

---
## 00:00:01 – 00:05:00

Buenas noches. Bueno, como les adelantamos la clase pasada, hoy vamos a ver un tema que se llama representación interna de datos. Y como dijimos el viernes, es uno de los temas complejos que tiene este curso. Yo diría que es uno de los dos temas complejos de entender. O más que entender, de aprender. Que significa algo más que aprender. Significa de internalizar.

de hacer propio el conocimiento que implica este tema. Porque en particular eso no es tan sencillo. Resulta que no es tan sencillo como me parecía. Por eso es que le vamos a dedicar dos clases a este tema y vamos a tratar en estas dos clases de inculcarles algunas ideas digamos, importantes vinculadas a la representación interna de datos. Lo primero que hay que decir es, la vez pasada nosotros estudiamos los códigos, los sistemas de codificación, en particular estudiamos sistemas de codificación binario, aquellos que basaban la asociación entre los objetos que yo quería codificar y los códigos binarios a través justamente de colecciones ordenadas de C2 y C1, llamados estos códigos binarios.

¿Por qué? Porque eran en definitiva los que entiende, los que manejan las computadoras modernas. Y por tanto, dijimos... Vamos a precisar de sistemas de codificación que nos permitan asociar los distintos tipos de objetos, los distintos tipos de datos que voy a estar trabajando en las computadoras. Tengo que representarlos, tengo que trabajarlos en función de una representación, de algo que lo reemplaza, que está en lugar de. En la computadora... No vamos a tener una imagen, no vamos a tener un número, no vamos a tener un sonido, no vamos a tener el sal de una cuenta.

Vamos a tener una representación de esos objetos de información. Y ahí es donde entran los sistemas de codificación que vimos el otro día. También vimos el otro día que los sistemas de codificación cuando se aplican al mundo real se enfrentan con la dificultad de que el mundo real es falible y entonces pueden existir errores. Y estudiamos una serie de mecanismos, tanto de sistemas de codificación que nativamente tienen la propiedad, como de mecanismos para agregarle posibilidad de manejar errores a sistemas de codificación que no lo tienen. Eso lo vimos el viernes. Bueno, ahora, a partir de ahora, lo que vamos a comenzar a ver, vamos siempre a considerar que son sistemas de distancia 1.

O sea, no nos va a preocupar el tema de los errores. Porque ya aprendimos cómo se puede hacer para, a partir de un sistema de codificación que tiene distancia 1, llegar a tener un sistema de codificación que sea capaz de manejar los errores. Con lo cual, el tema de los errores no nos va a preocupar en el capítulo de representación interna de datos. Entonces, es fundamental ya desde ahora... Empezar a vislumbrar que hay algunas diferencias entre, por ejemplo, que quizás es la más confusa de todas, lo que es un número y lo que es la representación de un número en la computadora.

## 00:05:02 – 00:10:03

Vamos a ver un poco más adelante en esta clase que son cosas que se parecen mucho. Si uno las mira dice, bueno, pero... ¿Cuál es la diferencia? La diferencia es conceptual. Mientras que el número es una entidad de la disciplina, digamos, de la matemática, podríamos decir, y que es una entidad por sí misma, su representación tiene limitaciones. O sea... Yo cuando pienso en un número, pienso en cualquier número posible y todo número es posible para mí.

El concepto abstracto de número es algo que no tiene límites. En cambio, las representaciones de los números en las computadoras sí tienen límites, sí tienen condiciones, tienen ciertos campos de limitación del alcance de esa representación en la computadora. Es un punto que ya conviene señalar porque está un poco en la base de la complejidad de entender esto. Lo otro que hay que entender es que no es unívoca. La representación interna de los datos, o sea, de los objetos de información, no es unívoca. En el sentido que, si bien sería razonable, y de hecho los sistemas de codificación tratan de lograrlo, y se espera que lo logren, que a cada objeto le corresponda, digamos, un...

Un código binario, un mismo código binario, podría representar objetos de muy distinto tipo en función de sistemas de codificación distintos. Porque fíjense que, claro, como yo uso siempre códigos binarios, colecciones ordenadas de C2 y C1, ¿Cómo voy a poder distinguir así, a simple vista, viendo ceros y unos, si eso está representando un número, está representando una imagen, un sonido, el saldo de una cuenta bancaria o una fruta? Como el ejemplo que pusimos el otro día. Y a priori no lo sabemos. Entonces, la representación...

interna de datos es contextual. ¿Qué quiere decir esto? Que va a depender de la interpretación. O sea, el significado de un cierto código binario, a qué representa, va a depender de en qué contexto lo utilice. Y eso es responsabilidad del programador de la computadora. del que hace el software, del que utiliza la computadora para procesar la información. La computadora sólo entiende de ceros y unos y sólo implementa en forma básica en su hardware ciertas operaciones binarias.

¿Qué quiere decir operaciones binarias? Operaciones realizadas sobre unos y ceros. Después vamos a ver cuáles son el tipo de operaciones que las computadoras implementan por hardware. Y esas operaciones binarias que son, digamos, trabajan sobre el espacio de ceros y unos y dan como resultado elementos de ese espacio. Se pueden aplicar a distintos códigos binarios y le dan como resultado otros códigos binarios. Y la consistencia y la coherencia de que ese resultado sea la representación de lo que quiero hacer o de lo que espero como resultado de esa operación, de esa manipulación que yo voy a hacer, depende del programador.

La computadora no entiende nada. tengan ese concepto desde ya. La computadora es una máquina absolutamente tonta.

## 00:10:04 – 00:15:04

Siempre hace lo mismo. Siempre hace las mismas operaciones binarias en su hardware. Y si el resultado es un entero consigno, es un entero, es un número fraccionado, es una imagen del sol o es 10 kilos de uva, es un problema mío, no de la computadora. La computadora no entiende nada de todo eso que he estado hablando yo. Nada, cero. Entonces, es muy importante tener claro ese concepto. el concepto de que los códigos binarios pueden representar distinto tipo de cosas, multiplicidad de cosas, que las operaciones que yo haga con los códigos binarios pueden dar resultados consistentes o no, y eso la computadora no lo controla, y que en definitiva, ¿qué representan esos códigos binarios?

Va a depender del contexto en el cual los estoy utilizando. Y es total responsabilidad del programador, del que diseña el sistema y realiza la programación, los programas que va a ejecutar ese sistema, para ver cuál va a ser ese resultado. Entonces, hecho estos... Estas alertas, estas primeras observaciones para ir generando en ustedes esa idea de por dónde puede venir lo complicado de este asunto. Pasemos ahora a ver mecanismos de representación de distintos tipos de datos que son habituales ya sea que tengan o soporte directo en hardware o que tengan soporte por la mayoría de los lenguajes de programación que se implementan encima del hardware.

Si bien nosotros en este curso vamos a estudiar en su momento cómo se programa, entre comillas, al nivel más cercano al hardware, que es el lenguaje de máquina, es como directamente manejan las operaciones básicas las computadoras, Normalmente, nosotros en tanto ingenieros de software vamos a trabajar a nivel de programas, a nivel de lenguajes de programación que son los responsables de implementar los distintos tipos de datos que también van a soportar en forma nativa esos lenguajes y luego habrá otros tipos de datos que serán manejados a través de programas realizados en esos lenguajes. Ahora nos vamos a ocupar entonces de analizar esos tipos básicos que lo implementa o los lenguajes de programación o el hardware propiamente dicho.

Y arranquemos con uno bastante sencillo. El tipo de datos carácter. El tipo de datos carácter es un mecanismo para representar a través de códigos binarios las letras, o sea, las letras mayúsculas, las letras minúsculas, lo que es texto, los dígitos decimales, o sea, para ahora sí escribir números, igual que los escribo en papel, para tener caracteres especiales, que son caracteres de puntuación, por ejemplo, que usamos habitualmente en el lenguaje escrito, el punto, el punto y coma, la coma, para tener...

algún carácter también especial, como por ejemplo el signo de pesos en nuestra región, el signo de libra esterlina en Inglaterra. Tener los caracteres propios o particulares de los distintos idiomas que hay en el mundo.

## 00:15:04 – 00:20:07

Por ejemplo, nosotros tenemos la enie, el español tiene la enie, que no es... habitual encontrarla, creo que en ningún otro lenguaje hablado o escrito del mundo. Por ejemplo, el portugués tiene la cerilla, que tampoco es muy común, el francés también lo tiene, pero es propio de ciertos lenguajes. Entonces, todos esos caracteres, todas esas letras, símbolos, números, dígitos que usamos en el lenguaje escrito, vamos a querer representarlos porque vamos a querer, por ejemplo, procesar texto en mis computadoras. Quiero editar texto, escribir cartas o escribir programas, por ejemplo. Y para eso necesito un mecanismo que me permita representar estos caracteres.

Como dijimos, las letras, tanto mayúsculas... como minúsculas, símbolos, como de pesos, como el Ampersand, algún otro, por ejemplo signos de puntuación, el punto y coma, los dos puntos, puede haber otros y también hay un conjunto que se llama caracteres de control. Estos caracteres existieron prácticamente desde el inicio de las computadoras porque Para sacar la información de las computadoras siempre hubo que hacer algo.

Lo primero que existieron fueron las impresoras o sistemas similares, como podían ser teletipos, otra cosa que existió en las primeras décadas de la informática, allá por los 40 y los 50 del siglo pasado. Y entonces, por ejemplo, yo para poder mandar imprimir caracteres a una impresora, necesito además de todas esas cosas que vimos que son las formas que yo escribo, necesito darle órdenes a la impresora. Por ejemplo, que avance a la línea siguiente. Por ejemplo, que vuelva al principio de la línea. Son caracteres como, por ejemplo, el llamado LF o Line Feed. y el CR, Carriage Return, retorno de carro. El retorno de carro vuelve, el cursor, por decirlo así, vuelve a la impresora, al principio de la línea, y el Line Feed, o alimentación de línea, avanza hacia la línea siguiente del papel para escribirlo.

¿Alguien sabe por qué se llama Carriage Return, o retorno de carro retorno? ¿Es el carácter? Es por la máquina de escribir, exactamente. La máquina de escribir antigua, que posiblemente ustedes hayan visto en algún museo o en la casa de un bisabuelo o algo por el estilo, eran unas armatostras así enormes de metal que tenían teclas que hacían mover unos, digamos, ¿cómo llamarlos?, Eran unos moldes de metal que tenían la letra dibujada, que pegaban sobre una cinta entintada y eso sobre la hoja. Claro, entonces uno venía escribiendo y cada vez que uno apretaba una tecla, el carro se movía para permitirme escribir la letra siguiente en el lugar de al lado.

El tema de momento llegaba hasta el fin de la línea. Bueno, ¿cómo hacía para comenzar? Entonces... Había una palanquita que yo le pegaba así y movía el carro, porque eso se movía como un carro, o sea, arriba de la máquina de escribir se iba moviendo el papel para poder dejarme que escribiera en el lugar correspondiente. El salto de la línea que hacía, el papel estaba agarrado con un rollo, un rodillo, y el rodillo, clic, hacía un movimiento así y giraba y entonces... En realidad, vos con ese golpe hacías un Carrier Return Line Feed, porque hacías todo en la misma movida. Tan acostumbrada estaba la gente a usar maquinaria de escribir que cuando crearon

## 00:20:08 – 00:25:07

las primeras impresoras, le hicieron el mismo concepto, como que tuvieran un carro. No tenían carro, eran distintas, pero hicieron el mismo concepto. El mismo concepto y dejaban esos caracteres de control. Hay otros caracteres de control de distinto tipo. Vamos a ver. Normalmente se reservan algunas decenas de caracteres de control para comunicaciones, para cambiar de set de caracteres. Hay un montón de cosas. Pero en definitiva, todos estos caracteres necesitan ser representados a través de un código binario.

Esto fue un problema hasta ya por fines de la década del 60 y principios de los 70 del siglo pasado, porque cada fabricante de computadoras representaba las letras, los números, todos estos caracteres como quería. No había ningún estándar. Mientras... El mundo era un mundo en el cual las computadoras trabajaban en forma aislada, cada uno procesaba en su computadora, sacaba los listados en las impresoras y no había mucho para hacer. como que no fue tan necesario que hubiera un estándar. Pero a medida que las computadoras empezaron a tener la necesidad de intercambiar información y sobre fines de la década del 60 del siglo pasado aparecen las primeras redes de computadoras a distancia, o sea, computadoras interconectadas.

Por ejemplo, así en esa época nace el proyecto DARPA. El proyecto DARPA es lo que da lugar a internet en 1969, como un proyecto para interconectar las computadoras de las principales universidades de Estados Unidos con el Departamento de Defensa de Estados Unidos para participar en proyectos de defensa. Entonces ahí, claro, no todas las universidades tenían la misma marca de computadoras, tampoco coincidían necesariamente con la marca que usaba el Departamento de Defensa, los distintos, digamos, centros de investigación que participaban de esa potencial red. Y nació la necesidad de crear un estándar.

Y así nace posiblemente el que haya sido el primer estándar formal. Existía uno previo que era de IBM. Pero claro, era un estándar, un estándar impuesto. O sea, era el que usaba IBM, como IBM era posiblemente el principal fabricante de computadoras en esa época. Bueno, mucha gente o muchos fabricantes seguían ese estándar propuesto por IBM. Pero el que vamos a mencionar, que es el código ASCII, fue... El primer sistema de codificación estándar propuesto por una organización de estándares. Esa organización se llama ANSI. ANSI significa American National Standard Institute.

El Instituto de Estándares Nacional Americanos, o sea, de Estados Unidos. Y ASCII significa algo así como American Standard for Code Information Interchange. O sea, el estándar americano, el AC de Norteamérica, para intercambio de información codificada. Y el código ASCII representaba en 7 bits, Las letras mayúsculas, las letras minúsculas, los dígitos, los símbolos, más o menos símbolos de peso, los signos de puntuación, algunos caracteres de control y demás. Y la forma de hacerlo, claro, en los caracteres como que no hay mucha otra alternativa, se hace por una tabla. Entonces hay una tabla.

que tiene 8 columnas numeradas de 0 a 7 y que tiene 16 filas numeradas del 0 al F.

## 00:25:11 – 00:30:12

Y entonces esta tabla lo que tiene ahí adentro es el carácter impreso que representa Por ejemplo, acá en la columna 4, fila 1, está la letra A mayúscula. Y en la columna 6, fila 1, está la A minúscula. En la columna 3, fila 0, está el 0. Acá está el 1, acá está el 2. Bueno, acá sigue el B, acá sigue el B. ¿Cómo se arma la tabla? ¿Cómo se lee la tabla? Bueno, acá estamos usando uno de los trucos que alertamos la vez pasada cuando vimos el sistema hexadecimal de expresión de números.

Y dijimos, el sistema hexadecimal se usa muchas veces como forma compacta de representar, de expresar códigos binarios. Porque hay una relación muy directa entre el código, o sea, la base 2 y la base 16. ¿Qué quiere decir que la A está en ese lugar? Quiere decir que la A se representa por el 4, 1, el hexadecimal, que en realidad está queriendo decir que esto es el código binario 1, 0, 0, 0, 0, 0, 1. Si observamos, son 7 bits... Y los bits, si son, esos 7 bits son el 1, 0, 0, 0, 0, 0, 1, eso en el código ASCII es la letra A mayúscula.

¿OK? Por ejemplo, el 0, es decir, vamos a ponerle las comitas para que quede claro que es el carácter 0 y no el número 0. El carácter 0 se representa por esa tabla como el 0x30. 3 es la columna, 0 es la fila. Eso me está diciendo que en realidad esto es el código binario 011000000. Sí, primero está la columna y después la fila. Bien, primera sutileza que voy a resaltar. Fíjense en que para el 0 escribí que el código binario es 0110001. Los códigos binarios se escriben rellenando con ceros hasta el tamaño del código.

No son números, son códigos. El código ASCII es un código binario de 7 bits. Por lo tanto, todo código particular que representa el objeto tiene 7 bits. Ni uno más, ni uno menos. Ahora bien, una observación desde ya. La unidad de almacenamiento estándar básica de las computadoras, en particular a partir de la década del 70, Es el byte. El byte son 8 bits. Y en general, luego las computadoras tienen siempre como unidad básica de información una potencia de 2 de byte, cantidad byte. Entonces, las máquinas van a ser con unidad básica de 8 bits de byte, de 16 bits, 2 bytes, de 32 bits, 4 bytes, de 64 bits, 8 bytes.

Pero siempre el byte es como lo menos que yo puedo manejar, transferir, escribir en un disco, lo que sea, a nivel de la computadora. Por eso que si bien el código ASCII es de 7 bits, Normalmente, las computadoras almacenan cada carácter en un byte, o sea, desperdician un bit.

## 00:30:12 – 00:35:12

Y ese bit queda en cero. Cuando estoy hablando de código ASCII, ASCII puro, el tema que ya nadie usa el ASCII puro. Perdón, hay una excepción. que continúa estando escrito en ASCII puro. ¿Alguien sabe qué es lo que está escrito en ASCII puro? ¿Alguien sabe lo que es el IETF? El IETF es el Internet Engineering Task Force. la Fuerza de Tareas de Ingeniería de Internet, que es la que establece los estándares de Internet y lo hace a través de un mecanismo que se llama RFP, que en realidad significa Request for Proposals, o sea, una solicitud de propuestas.

Es curioso que se llame propuesta a algo que termina siendo un estándar, pero como que en realidad cuando uno presenta la propuesta es evaluada por la IETF y se puede convertir en un estándar, Todos los estándares de protocolos TCPIP, HTTP, XML, todas las cosas que ustedes ven en Internet, que se usa en Internet, están definidas a través de este mecanismo RFP. Y por definición, los RFPs se escriben codificados en ASCII. Nada más. No se puede usar nada más que ASCII. O sea, son horribles de leer porque tienen un formato espantoso. totalmente, digamos, antiguo, por decirlo así. Pero la gracia es que el ASCII es lo más universal que existe.

Vamos a ver en un ratito por qué, por qué tiene esa propiedad. Bien, entonces, código ASCII es esto. En particular, por acá, el... El 0D es el Carriage Return y el 0A, si no me equivoco, es el Line Feed. Los menciono porque son dos caracteres bastante habituales de encontrar por ahí en la vuelta. Las dos primeras columnas del ASCII se reservan para caracteres de control. O sea, que teóricamente no son caracteres imprimibles. O sea, no están pensados para que yo los lea, sino están pensados para que las máquinas los interpreten.

Por ejemplo, las impresoras. Por ejemplo, los modems, los mecanismos de comunicación antiguos. ¿Ok? Bien, ¿preguntas hasta aquí? ¿Alguna duda? ¿Se entendió el ASCII? ¿Sí? Bien. Bien. Esto estuvo muy bueno, fue un avance muy significativo respecto a lo que sucedía antes que existiera el código ASCII.

Aunque, claro, también apareció enseguida, o quedó en evidencia enseguida, que ese estándar tenía algunas limitaciones. Y la primera limitación empezaba por la A del nombre. El American había sido tan American que hasta se habían olvidado, por ejemplo, de incluir entre los caracteres representados la libra esterlina. O sea, no solamente usaban únicamente las letras que se usan en inglés, sino que otro país de habla inglesa como es el Reino Unido no podía representar su signo de moneda porque no estaba. Entonces ahí se armó un lío bastante interesante y empezaron a aparecer intentos de solución que fueron inicialmente Intentos que hacían una especie de adaptación del ASCII para cada país, donde se tomaba un conjunto de caracteres y se lo cambiaba por otro que incluyera algunas cosas.

Por ejemplo, el de peso se cambiaba por el signo de libra para Inglaterra, se sacaba un carácter raro y se ponía otro para contemplar las erillas, ese tipo de cosas. Eso, si bien duró un tiempo, no tuvo mucho andamiento.

## 00:35:12 – 00:40:17

Y en particular, cuando surgió el PC de IBM, IBM dijo, bueno, ¿qué hacemos con esto? IBM tenía dos problemas a resolver. Uno es que quería vender la computadora a todo el mundo. Y entonces, tener un sistema de codificación que solamente hablaba en inglés era un problema. Y también tenía, el otro problema que tenía era, bueno, las primeras pantallas, los primeros monitores que sacó el MPC eran monitores de texto. No tenía gráficos. Era muy aburrido, ¿no? Como monitor era una cosa... un poco atractiva.

Entonces dijo, vamos a poner una cantidad de caracteres gráficos que me permitiera hacer cuadraditos, digamos, subrayados y cosas que por lo menos le dieran un poco de color, de forma a los textos que yo tenía. Y ahí sacaron lo que, digamos, tuvo varios nombres. Vamos a llamarle el... El ASCII VM, nosotros, tiene un nombre por ahí que es código 432 o 438, no me acuerdo. Está en las notas, lo pueden ver en las notas. ¿487? Está, el código 487.

Y esto que fue, bueno, agarraron y dijeron, dado que vamos a guardar el ASCII en un byte, Vamos a usar los 128 códigos binarios que estamos usando para el ASCII, para agregar otras cosas. Y ahí metieron... Sí. 3, 7. 3, 7. Ah, sí. 3, 7. Perdón. 4, 3, 7.

Bien. Usemos esos 128 caracteres que nos quedan, códigos binarios que nos quedan, para representar caracteres de los distintos lenguajes occidentales, por lo menos. el español con la ñ, el portugués y el francés con la cerilla, el alemán que tiene varias letras medias raras. Bueno, pongamos todo eso por ahí y además vamos por una cantidad de caracteres gráficos como rayas enteras, horizontales, verticales, en esquina, dobles, para hacer cosas más bonitas en mis pantallas. Y así nace este ASCII VM o código 437, que fue muy popular durante los primeros años de la computación PC, los primeros años de la década del 80, donde el PC impuso este uso.

No es un estándar de comité o de organización de estándares como es el ASCII, o como va a ser el otro que vamos a mencionar a continuación, pero fue un estándar de la industria. Es decir, el peso que tenía IBM, más todos los fabricantes que construyeron los clones de los IBM PC, ayudaron a construir un estándar de facto. De hecho, que es este, el código 437. Luego, visto que... Había la necesidad de generar un estándar que cubriera algunos idiomas, algunos lenguajes escritos que IBM había omitido considerar en su ASCII extendido.

Surgió el llamado ISO 8859-1. ISO es la International Standard Organization. A diferencia de ANSI, que es un instituto de normalización americano exclusivamente de Estados Unidos, ISO es una institución que depende de Naciones Unidas, por lo tanto es internacional y se dedica, su función es básicamente crear Normas, crear estándares de alcance internacional. Y así tiene muchos estándares. Por ejemplo, ustedes cuando van a comprar hojas para la impresora piden de tamaño A4.

A4 es un estándar de la ISO. O sea, el tamaño de la hoja A4 está definido por la ISO. Hay otra cantidad de cosas que hace la ISO, por ejemplo, el protocolo Ethernet, que es una cantidad de estándares de todo tipo y color. Y entre ellos definió un juego de caracteres o un sistema de codificación de

## 00:40:17 – 00:45:18

caracteres que en este caso, al igual que este tenía 8 bits, este también tenía 8 bits, pero con dos características bastante complicadas. 1. Tenía, sí, las letras de los lenguajes que tenía también el ASCII extendido de IBM, pero en lugares distintos. Entonces, por ejemplo, la ENIE en el ISO 8859 no está en el mismo lugar que la ENIE en el de IBM. Segundo, tenía eliminado todos los caracteres gráficos, esos que había inventado IBM para hacer cosas lindas, había puesto otros juegos de caracteres de otros idiomas que habían sido dejados de lado.

Con lo cual, generó la complicación que por un tiempo convivieron dos estándares de 8 bits que en la parte baja coincidían ambos con el estándar ASCII. Por lo tanto, mientras uno escribía en inglés estaba todo bien. Pero si uno escribía en idiomas que no fuera inglés, había un problema si la otra punta que recibía el mensaje no sabía en qué sistema de codificación estaban los caracteres. Y eso pasó. Sigue pasando hasta el momento, hasta el día de hoy. Por ejemplo, a nivel de sistemas de correo electrónico y demás, los primeros lectores de correo electrónico, los primeros servidores de correo electrónico que existieron, no tenían mucha precaución en declarar con qué se estaba codificando y entonces uno terminaba leyendo cosas muy raras porque estaba, por ejemplo, el texto original estaba codificado usando el extendido de IBM Y resulta que el lector estaba usando el ISO 8859.1.

Sí, sí. Y eso es por la codificación. En realidad es porque no entendía la codificación de la ENI. Pero tiene que ver con el problema de, si usás distintos sistemas de codificación, tenés problemas para sincronizar o para acordar entre los extremos de una comunicación y entender lo que está escrito. Bien. Esto sigue evolucionando porque también Ese guión 1 significa en realidad latín 1, porque ISO, digamos, tenía este sistema de codificación orientado a los lenguajes latinos.

O sea, los que derivan del latín, por decirlo así, que son todos lenguajes occidentales. Todos los que básicamente se hablan en Europa Occidental y en las Américas y el Caribe. Pero, ¿qué pasa? Ese estándar no contemplaba, aunque tenía otros que sí intentaban hacerlo, no contemplaban otros idiomas, otros lenguajes escritos, incluso que son más complejos que los latinos. Los lenguajes latinos tienen la característica que formamos las palabras a partir de caracteres, a partir de letras. Hay otros lenguajes, típicamente en Asia, que son silábicos.

O sea, que la unidad constructiva no es la letra, sino que la unidad constructiva son las sílabas. Y tienen muchísimas más sílabas que las que tenemos nosotros como letras. Y peor aún, hay lenguajes escritos... que son ideogramas. Por ejemplo, los lenguajes en China, o también en Japón, los lenguajes escritos más antiguos son de tipo ideograma o pictograma, o sea, son dibujos, son ideas hechas un dibujo, donde cada palabra es un dibujo distinto. Entonces, imaginen ustedes que la cantidad de símbolos distintos que yo preciso para poder escribir cosas

## 00:45:19 – 00:50:19

en esos lenguajes silábicos o lenguajes de tipo ideograma son mucho más que los 256 que me permite tener 8 bits de código binario. Y así, digamos, se trabajó mucho en la década del 80 del siglo pasado en estandarizar sistemas de representación de caracteres que pudieran ser universalmente utilizados o sea que fuera común para todos los países del mundo y que de una forma digamos fueran aceptados por todos los fabricantes de computadoras, fabricantes de sistemas operativos, fabricantes de lenguaje de programación y de aplicaciones y de todo En ese momento hubieron dos proyectos o dos, digamos, iniciativas. Una fue el proyecto Unicode.

Y el otro fue el estándar ISO, y aquí me tengo que fijar, el 10646. que de alguna forma intentaban atacar el mismo problema. El proyecto Unicode era un proyecto mucho más ambicioso. Nació en un consorcio de empresas que buscaban no solo tener capacidad de representar caracteres de cualquier, o mejor dicho, palabras en cualquier idioma, textos en cualquier idioma, sino que también iban un paso más allá y buscaban también representar lenguajes de los que no corresponden a lenguajes hablados. Por ejemplo, el lenguaje matemático, el lenguaje químico, o sea, símbolos matemáticos, símbolos químicos, símbolos físicos de la física.

Entonces, el proyecto Unicode es un proyecto realmente muy ambicioso, que es muy extensible y que al día de hoy Creo que andan por ahí algo así como casi 150.000 caracteres distintos tiene representado el proyecto Unicode. El ISO, el estándar ISO 1646, toma parte o intenta ser compatible porque hubo un acercamiento entre el proyecto Unicode y la ISO, la Organización de Estándares Internacional, para compatibilizar el estándar que reponía ISO con el de Unicode y así nace que el ISO 1646 tiene sus puntos de contacto En particular, en lo que refiere a todo lo que es caracteres de idiomas hablados y escritos a partir de idiomas hablados, son coincidentes, básicamente.

Lo que no incluye el ISO son las otras cosas que le agrega el proyecto Unicode. Entonces, tanto este como este, los dos... tienen en común que son compatibles con el ASCII de 7 bits. O sea, la codificación de las letras de idioma inglés y los símbolos que tiene el ASCII original, tanto en el ISO 10646 como en el proyecto Unicode, sigue siendo igual que ASCII. Y ambos coinciden en cómo codifican el resto, que es diferente de cómo codificaba el 8859-1 y cómo codificaba IBM.

O sea, a partir de ahí empiezan las diferencias. Y hay distintos sistemas de codificación, o mejor dicho, distintas formas de generar los códigos binarios. asociado a cada uno de los caracteres. El proyecto Unicode a cada código binario le llama punto de codificación. El punto de codificación o código binario está vinculado a una letra específica de un idioma específico. Para el caso del ASCII corresponde a los idiomas latinos anglosajones, que hablan

## 00:50:19 – 00:55:05

inglés. Después tiene para el español, tiene para los idiomas más extraños que hayan visto ustedes sobre la faz de la Tierra. Y como es un proyecto colaborativo además, como que va incorporando nuevos, creo que recientemente incorporaron el quechua, como lenguaje que está representado. Alguien intentó incorporar el lenguaje de Clindon, pero no se aceptaron. ¿Saben lo que es el lenguaje de Clindon? Bien. Entre las distintas formas de codificar, las dos más usadas son el UTF-8 El UTF-16.

El UTF-8 es un sistema de codificación que codifica en forma variable en un número de bytes variable. El UTF-16 codifica en 16 bits, o sea, en 2 bytes. El UTF-8 es posiblemente el más utilizado, por lo menos a nivel internacional. Y consiste en representar los códigos del ASCII, los representa en un solo byte y ese byte empieza con cero. O sea, es esto con un cero delante. Los lenguajes del tipo occidental, o sea que pueden ser representados, digamos, no necesitamos tantos caracteres, se representan en 2 bytes.

Donde, de alguna manera, el primer byte indica que es un código con el bit más significativo prendido. Indica que pasamos a la otra tanda, digamos, por decirlo así. Y finalmente, los lenguajes de tipo asiático, el mandarín simplificado, el katakana, es decir, los que son silábicos, se representan típicamente con tres bytes. Lo que tiene de bueno esto es que ahorra información cuando no preciso. O sea, adecua el tamaño de los archivos que intercambio con el texto en función del idioma que estoy utilizando. Y eso es más eficiente que usar todo de 16 bits o ocupar todo con tamaños más grandes de caracteres.

Entonces, el UTF-8 es posiblemente hoy uno de los más utilizados a nivel de sistemas de correo, páginas web y demás. Sin embargo, las especificaciones originales, por ejemplo, del HTTP o del XML, conservaban el ISO 8859. Y ahí tenemos un pequeño problemita porque no son totalmente compatibles y volvemos a tener el lío de que si codificamos en UTF-8 se ven cosas raras. Y por eso es que seguimos todavía teniendo que estar preocupados de esa codificación por más que ahora... Los lectores de tipo que leen HTML, por decirlo así, y que leen el formato del correo electrónico estandarizado, en el formato estandarizado se indica en qué está codificado el texto para que el lector pueda adaptarse correctamente.

a el sistema de codificación de caracteres que usó el emisor y poderlo correctamente. El problema es que no siempre los lectores respetan ese campo y entonces a veces ocurren, siguen ocurriendo cosas raras. Bien, ¿se entendió más o menos esto? ¿Preguntas? Bueno. Si no hay preguntas, vamos a pasar ahora... al siguiente.

## 00:55:38 – 01:00:36

que es el tipo string. El tipo string o tipo cadena de caracteres es un tipo que se construye en base al carácter. Y hay dos mecanismos históricos de construir cadenas de caracteres. El llamado, o que podríamos decir, el tipo registro, donde la cadena está formada por una pareja largo-cadena, y la denominada ASCII Z donde es la cadena terminada en NULL. NULL es un carácter que está en todos los sistemas de codificación Y en todos los sistemas de codificación, adivinen qué código negativo tiene.

Todos ceros. Exacto. El ASCII, el IBM, el ISO 8859, el UTF-8, todos tienen el carácter null, el codificado de la misma manera. Es todos ceros. Y entonces... Para el caso del ASCII Z, que es posiblemente el más utilizado, en particular lo usa el C, lo que sucede es que las letras, los caracteres de la cadena se representan A través del código, en el caso del nombre, sugiere el código ASCII. Pero en realidad puede ser ASCII, puede ser 8859, puede ser IETF8.

O sea, el código que utilice el lenguaje de programación, el sistema operativo o la aplicación que yo estoy haciendo, en definitiva. Y al final de esa cadena de códigos binarios ASCII, que representan cada una de las letras de esa cadena de caracteres, hay un carácter null que indica que terminó el string, terminó la cadena. El otro, el de tipo registro, se representa mediante una pareja de elementos. Uno es el largo, es un número entero. Y el otro es la cadena de caracteres donde el campo de largo indica justamente cuántos caracteres contiene la cadena.

Algún lenguaje de programación, por ejemplo el Pascal, el lenguaje de programación Pascal usa el primer formato. Lo usa como una pareja de valores. ¿De acuerdo? Bueno. Entonces, con esto vamos a ir abandonando... los caracteres, abandonando lo que es las cadenas de caracteres y ahora vamos a comenzar a analizar otro tipo de datos muy habitual, los números. O sea, ya vimos cómo trabajamos con textos, ahora vamos a trabajar con números, que es algo claramente uno de los objetivos primarios de trabajar con computadoras.

Y entonces vamos a comenzar por ver la representación de números naturales. ¿Qué quiere decir números naturales? Números positivos o cero. La representación natural, valga la redundancia para el tipo de números naturales, es... la representación binaria. La representación binaria de números consiste en representar los números por su expresión en base 2, lo cual parece bastante natural.

O sea que el código binario que voy a usar para representar los números, en esta forma de representarlos, es

## 01:00:38 – 01:05:44

la misma, entre comillas, porque vamos a ver algunos detalles, la misma que su expresión en base 2. ¿Perdón? Ahí va. Pero acá empiezan las diferencias. Y acá viene la cuestión clave. que es el problema de entender la diferencia entre la representación binaria y la expresión en base 2. La expresión en base 2 de un número siempre es posible. Cualquier número que ustedes me den, yo lo puedo expresar en base 2. Pero no es cierto que cualquier número puede ser representado en binario, o en representación binaria.

¿Por qué? ¿Por qué? Porque el número de bits dedicado es finito. Yo voy a dedicar n bits a representar mis números en representación binaria. Y por tanto, aparece un concepto que no aplica para nada a las expresiones de los números en base 2 y sí aplica a la representación de números en binario, que es el rango. el rango de la representación. Rango significa entre qué número y qué número puedo representar. Si yo tengo n bits. Para representar un número en binario que se hace a través de su expresión en base 2.

Y estoy hablando de positivos y cero. O sea, naturales. No son con signo, son sin signo. ¿Cuál sería ese rango? ¿Dos? A la n menos uno. ¿Dónde va el menos uno? Bien. Entonces, primero... El número natural más chico que puedo representar, ¿cuál es? El cero. Entonces, n tiene que ser mayor o igual que cero y tiene que ser menor o igual que dos a la n menos uno.

Esto es clave. para empezar a diferenciar lo que es la representación de un número de lo que es su expresión en base 2. Si bien a nivel del código binario son muy parecidos, la otra diferencia, ¿cuál es? El código binario tiene ceros a la izquierda. O sea, cuando yo pongo n bits, son n bits, ya sean ceros o unos. No importa, tengo que ponerlos n. ¿OK? La diferencia está en que con n bits puedo representar esos números. Puedo presentar 2 a la n números porque son las combinaciones de 0 y 1 tomadas de n. Y, por tanto, el rango de números posibles que yo puedo representar si tengo n bits dedicados a la representación va de 0 como el más chico a 2 a la n menos 1 como el más grande.

¿Se entendió esto? Bien. Hay un par de propiedades más que en este caso no tienen ningún sentido, pero que después nos va a importar cuando veamos otras representaciones más adelante. nos va a importar respecto a que son propiedades de las representaciones. Uno es, ¿cuántas representaciones del cero tiene esta representación? La respuesta es bastante obvia y trivial. ¿Cuántas? Una. Perfecto.

Otra pregunta que se hace normalmente es conserva el orden. ¿Qué quiere decir esto? Si yo comparo las representaciones, el resultado de esa comparación coincide con... ¿Con los números presentados coincide con la relación que existe entre los números

## 01:05:44 – 01:10:45

presentados? Sí, depende del codificador en realidad, ¿no? Dependerá del codificador. ¿Qué codificador? Si vos demandás, por ejemplo, 0, 0, 0, 0, 0, luego querés que la otra persona lea eso como un cero, depende qué codificador tenga. Tal vez es una persona que tú... No, pero no estoy hablando de eso. Estoy hablando de... Si yo, por ejemplo... Tomo la representación del número 20 en binario y la comparo con la representación del número 30 en binario.

Los códigos binarios comparados me dan que es más chico el 20 o que es más chico el 30. Me da bien. Sí, ¿por qué me da bien? Interesante, interesante cuestión. Permitime utilizar tu pregunta para escarbar en ella porque ahí empezamos a detectar algunos problemitas. Vos decís, es solamente un cambio de base. ¿Por qué dijiste eso? Sí. ¿Y por qué dijiste que es un cambio de base?

¿Por qué? 2 a base 10. Porque yo dije el código correspondiente a 20 y 30. Bien. Ese es un error bastante común que se comete. Y por eso dejame que lo use como ejemplo para colaborar con todos. Los números son mayor o menor con independencia en qué base los exprese. Un número es mayor que otro por la esencia del número. No importa si uno está en base 2 y otro está en base 10 y el otro al revés. O sea, la base en que está expresado un número no afecta su relación de mayor, menor o igual.

Eso es muy importante porque en realidad que las representaciones sean la expresión en base 2 es porque las computadoras trabajan en binario. Y es la forma más sencilla de obtener un código binario para representar el número. Pero el número que estoy representando, por ejemplo, es el 20, el concepto del número 20. ¿No? Esté en hexadecimal, en sexadecimal, en decimal, en binario, en octal o en base 3. No me importa. ¿OK? Estoy intentando saber ahora ese número que ligeramente es de una base que no sé ni siquiera cuál es.

Cuando lo represento en binario, si comparar las representaciones es lo mismo que comparar los números originales. Bueno, básicamente, como estoy usando la expresión en base 2, es como comparar números en base 2. Entonces, la respuesta es sí, se conserva el orden. No se ve bien la mano levantada por ahí, pero... ¿Por qué es posicional? Bueno, sí, a ver. Pasa que todas las bases que nosotros trabajamos, en realidad, no lo dije la vez pasada, pero... O capaz que sí. Los sistemas con base son posicionales. Entonces, importan los dígitos, la base y la posición de los dígitos.

Pero en realidad, la razón por la cual conserva el orden es porque, dado que la representación es casi lo mismo, y ahí entramos en ese terreno resbaloso, que la expresión en base 2, o si lo queremos decir en forma más precisa, el código que representa el número en tanto el número sea representable y coincide con su expresión en base 2, entonces estoy comparando números en base 2. ¿No? Y entonces el orden se conserva naturalmente. ¿Se entendió? ¿Se entendió por qué insistí en que los números se comparan como números no importa en qué base?

¿No? El 6 es mayor que el 101 en base 2. Y no importa que el 101 parezca más grande si lo mirara, porque el 101 está en base 2. Lo acabo de decir, está en base 2. Entonces, 6 es mayor que 5.

## 01:10:45 – 01:15:47

Y no importa la base. Y acá lo que estoy trabajando son con representaciones de esos números, en una representación muy particular, la binaria, que es tal que utilice un algoritmo que le asigne el código binario que coincida con la expresión de envase 2 del número. Y la siguiente pregunta. ¿Conserva operaciones? No. Acá vamos a hacer una aclaración. Vamos a hacer un poco de spoiler. Las computadoras soportan por hardware la aritmética binaria. O sea, saben sumar en base 2. Después vamos a ver que saben hacer alguna otra cosita más que eso.

Pero en principio, sumas en números en base 2, saben hacerlo. Entonces, Preguntarme si se conservan las operaciones es una pregunta interesante y quiere decir, si yo hago operaciones con las representaciones en lugar que con los números, porque la computadora solamente sabe trabajar con las representaciones, porque no sabe que es un número. ¿Voy a obtener la representación del resultado? Perfecto. La respuesta es sí, asterisco. Y este asterisco es muy importante si el resultado es representable.

Esta condición, en realidad, cuando luego veamos otras representaciones y analicemos esta misma pregunta, vamos siempre a asumirla. No es posible esperar que se conserve una operación si el resultado no es representable. O sea, porque si yo hiciera la cuenta por fuera y después la quisiera representar, no podría. Entonces, ¿cómo pretendería de que trabajar con los códigos binarios de los operandos me iba a dar el resultado? Imposible. O sea, que si bien la observación es muy correcta, porque es una condición que se necesita, En realidad, de alguna forma está implícita en la pregunta que estoy tratando de averiguar si en la condición obvia el sistema de representación conserva las operaciones.

Y cuando estoy hablando de conservar las operaciones, siempre me refiero a operar con las representaciones usando aritmética binaria. O sea, sumando como si estuviera sumando o restando en base 2. Bien, ya que estamos y acabamos de ver esta condición, ya podemos mencionar el otro detalle que tiene operar con las representaciones, que es... potencialmente el resultado que obtengo no es válido. ¿Por qué? Porque el resultado de la operación sobre los números originales, no sobre su presentación, ya de por sí no era representable. Ahí tengo una situación que la computadora, el hardware de la computadora, me va a ayudar a detectar.

Y esa condición es... que hubo carry o acarreo. ¿Y esto por qué? Porque si revisamos por un momento el algoritmo de la suma, vamos a hacerlo para 4 bits, para que sea más fácil, más rápido, y quiero sumar, por ejemplo, 1010 más 1000, para simplificar. ¿Qué estoy sumando? ¿Qué número es este? Es el 10. ¿Y este? 8.

El resultado me va a dar 18. Me tendría que dar 18, pero ¿qué pasa? ¿Qué números puedo representar con 4 bits? De 0 al 15. Por lo cual el resultado no es representable. Ya veo que me va a dar mal. Si hago la cuenta, me da 0, 1 más 0 me da 1, 0 más 0 me da 0, 1 más 1 me da 0 y me llevo 1.

## 01:15:49 – 01:20:50

¿Qué diría acá? Porque acá no tengo nada. 1 más 0 más 0 me da 1. El problema es que la representación es de 4 bits. Por lo tanto, lo que me daría será 0, 0, 1, 0. Que no es la representación del 18, obviamente. Porque no puede. Si ustedes se fijan, yo dije 0 más 0 me da 0. Y en realidad... Acarreo 0 para el siguiente bit. Sí.

Esto tal vez esté rebuscado. Pero si haces un círculo que vaya de 0 a 15, te das cuenta que el 18 sería 16 más 2, que es girarlo 2 más, ¿no? Después vamos a ver. Vamos a hablar sobre el tema más adelante. Pero la observación es correcta. Es el módulo. Que te queda el módulo, digo, 16. El resultado. Tenías el acarreo. Entre el primer dígito, ¿no? 0 más 0 me da 0, me llevo 0.

1 más 0 me da 1, me llevo 0. 0 más 0 me da 0, me llevo 0. Y 1 más 1 me da 0 y me llevo 1, ¿no? Es el famoso me llevo, ¿no? El vida carreo que me enseñaron en la escuela, me lo enseñaron con decimal, pero acá es lo mismo. Estoy haciendo el mismo algoritmo, ¿no? Este último acarreo, el que sale hacia afuera, digamos, de la cantidad de bits de la representación, es lo que se denomina el bit de carry o bit de acarreo principal. Es el último acarreo.

No es difícil entender que cuando tengo carry, cuando ese bit de carry es 1, ¿qué pasa? Da mal. ¿No? Para que el resultado sea representable, ese bit que sería el quinto bit en este ejemplo tiene que ser ¿cuánto? Cero. Si no es cero, está mal. Por lo tanto, la forma de saber... Si el resultado que obtuve es la representación correcta del resultado, o sea, si el resultado era representable y, por lo tanto, lo que obtuve es su representación, es fijarse el valor de ese último bit de acarreo, el denominado bit de carry.

Si carry es 0, está bien. Si carry es 1, está mal. ¿Se entendió? ¿Sí? Bárbaro. Ahora vamos a ver el tipo entero. En realidad vamos a ver distintas representaciones para el tipo entero. Es decir, los números con signos. Vamos a pensar por la representación llamada valor y signo. Valor y signo lo que hace es lo siguiente.

Dado el número n, distingue dos casos. Si n es mayor o igual que 0, es la expresión en base 2. Si quiere, vamos a ponerlo así, es n sub 2. en base 2. Y si es menor que 0 es 2 a la n menos 1

## 01:20:50 – 01:25:50

más el módulo de n en base 2. Capaz que quede un poco complicado decirlo. ¿Qué quiere decir 2 a la n más 1 más? O sea, ¿qué estoy haciendo? Sí, estoy poniendo el primer bit en 1. Entonces, estamos siempre hablando de n bits, ¿no? Siempre. Vamos a analizar las propiedades. Vamos a ver esta representación. ¿Qué rango tiene? ¿Qué rango tiene?

Bueno, claramente uno de los objetivos que tengo en toda representación es que voy a evitar confundirme números. Entonces, si claramente estoy usando el bit más significativo para indicar el signo del número, no puedo usarlo para también representar el número. O sea, el bit más significativo lo estoy usando para el signo. Con lo cual, ¿cuántos bits me quedan para el número? n menos 1. Entonces, ¿cuál es el menor o el más negativo de los n que puedo representar y cuál es el más positivo que puedo representar?

Vamos a empezar con el positivo que es más fácil. Sí. Es 2. Es 2 a la n menos 1, menos 1. Porque tengo n menos 1 bit para el número. ¿No? Porque dije, el bit n lo estoy usando para el signo, con lo cual me quedan n menos 1 bit para expresar el n, el número en sí mismo. Entonces, el número más grande que puedo escribir con n-1 bits es 2 a la n-1 menos 1. ¿Y cuál es el más negativo?

Sí, el opuesto de este. O sea que es menos 2 a la n-1 menos 1, lo que ustedes dijeron, menos 2 a la n-1 más 1. ¿Ok? Entonces, ese es el rango que admite la representación, valor y signo. Hoy habíamos hablado que íbamos a revisar algunas propiedades. Por ejemplo, representaciones de cero. Hay dos. ¿Cuáles dos? Cero. Sí. Hay un 0 positivo y un 0 negativo.

Tenemos dos representaciones del 0. Después, nos preguntábamos si conserva el orden, ¿no? ¿Cuál es la respuesta? No. Claramente no, porque... Los códigos correspondientes a los negativos son más grandes que los códigos correspondientes a los positivos porque tienen el bit más significativo en uno. O sea, claramente no conservan el orden. ¿Conserva operaciones?

Sumá menos 1 más menos 1. ¿Qué te da? Sumá menos 1 más menos 1. Vamos a hacerlo en 4 bits. ¿El menos 1 cómo es? 0, 0, 1. Más 1, 0, 0, 1. 1 más 1 es 0. Me llevo 1.

## 01:25:50 – 01:30:50

Me da 1. 0, 0, 1. Me quedo con 4 bits. ¿Qué me dio? El 2. No menos 2. El positivo 2. Si sumo positivo, no tengo problema. La suma positiva la conserva siempre que el resultado sea representable, ¿no? Pero los negativos, ¿no? Marchamos. ¿Qué?

Sí, tenés el mismo tipo de problemas. Exacto. Depende, pero te va a dar mal. O sea, la respuesta es no. OK. Bueno, la verdad que no tiene muchas propiedades interesantes esto, ¿no? Dos representaciones de cero, no conserva el orden, no conserva las operaciones. Pero tiene la virtud de ser muy sencilla. Que no conserva las operaciones no quiere decir que no pueda usarla. Puede usarla, pero va a tener que implementar la aritmética valor y signo a mano. O sea, va a tener que hacer rutinas.

que separen el bit de signos, se fijen la regla de signos, hagan la suma o la resta en función de lo que tengan que hacer y analicen cuál es mayor, pongan el signo, todo eso. O sea, hago un algoritmo y lo puedo hacer. Que no conserve la operación, digamos, no es determinante para no utilizar la representación. Pero sí, claro. Como que necesita bastantes recursos para hacer las operaciones. Sí. Es bastante sencilla para nosotros, ¿no? Para expresarlo rapidísimo.

Vamos a ver que algunas que se usan en realidad no son tan rápidas para el humano, ¿no? Para darse cuenta. O sea, la observación es correcta. Es fácil de ver, fácil de implementar, fácil de codificar, pero no tiene muchas propiedades interesantes. ¿Bien? Bueno. Acá no tiene sentido hablar del carry ni nada porque la operación no sirve para nada. Entonces, ni me preocupo de esto. Vamos a ver ahora la llamada desplazamiento.

Desplazamiento, también siempre considerando representaciones que utilicen n bits, lo que hace es representar n por la expresión en base 2 de n más d. Siendo d una constante de la representación, que se llama desplazamiento, justamente. Si bien d podría ser genéricamente cualquiera, habitualmente hay dos valores de d que se usan. Uno es 2 a la n menos 1 y el otro es 2 a la n menos 1 menos 1. La otra condición que tenemos que aclarar es que n más d tiene que ser positivo.

O sea que la expresión en base 2 tiene que ser de un número que ya es positivo, porque va a ser en binario directo. Es la expresión en base 2 como si fuera binario. O sea, n más d debe darnos positivo. O cero. Por lo tanto... De ahí podemos concluir que cuál es el rango de representación que tiene

## 01:30:51 – 01:35:51

el desplazamiento. ¿Cuál es el más negativo? Capaz que es más fácil ahora empezar por el más negativo. ¿Cuál es el más negativo? Menos d. Muy bien. Es menos d. Porque con menos d obtengo cero acá. ¿No? O sea, el número más negativo que puedo usar tiene que ser tal que esta suma de positivo cero. Con lo cual el más negativo que puedo usar es menos d. Si usara un negativo más negativo que menos d, esto daría negativo y no podría cumplir la regla.

¿Y cuál es el más grande? N menos B. ¿Cuál es el más grande de N? D. Es 2 a la N menos 1 menos B. O sea, lo más grande que puede ser esto es 2 a la n menos 1. Por lo tanto, el más grande de n tiene que ser eso menos d. ¿Se entendió el rango? ¿Sí? ¿Cuántas representaciones del 0 tengo? Una sola. Efectivamente.

Bien. Y ya que estamos, ¿en qué cambia elegir el d igual a 2 a la n menos 1 o elegir el d igual 2 a la n menos 1 menos 1? Sí. Exacto. La diferencia es el signo del 0. O sea, ¿a qué se parece el 0? No es el signo. En realidad es a qué se parece. ¿No? Porque a diferencia que nos pasaba en el otro caso, aquí los números positivos, ¿cómo tienen su bit más significativo?

En 1. ¿No? Entonces, yo quiero... que el 0 se parezca a los positivos, ¿cuál debería ser la codificación del 0? Exacto, 1 y todos 0. Y eso es, ¿ese número cuál es? Ese número es 2 a la n-1. Por lo tanto, el d, ¿cuál tiene que ser? ¿Cuál tiene que ser? No, justamente 2 a la de menos 1, porque si n es 0, ¿no?

¿Se entendió? ¿Sí? Algunos me miran con cara rara. A ver, va de vuelta. La elección del D entre esos dos valores posibles, 2 a la n menos 1 o 2 a la n menos 1 menos 1, me cambia la ubicación del 0 y hace que el 0 se parezca a los positivos por tener su bit más significativo en 1 o se parezca a los negativos por tener su bit más significativo en 0. Y la pregunta era, ¿cuál d corresponde a cada situación? O sea, si yo quiero tener el 0 parecido a los positivos, ¿qué d debo elegir de esos dos?

Y la respuesta, debo elegir aquel que haga que el d tenga un 1 seguido de todos 0. ¿Y ese cuál es? Porque n es igual 0, ¿no? Ese es el primero. 2 a la n menos 1 menos 1, ¿qué me da? ¿Cuál es el código binario que obtengo? 0, 1, todos 1 después.

## 01:35:52 – 01:40:58

O sea, un 0 seguido de todos 1. En cambio, el 2 a la n menos 1 es un 1 seguido de todos 0. ¿Se entendió? ¿Sí? Bueno. ¿Conserva el orden? Sí, conserva el orden. Es fácil ver que como yo le estoy sumando d a mis números, si yo comparo n1 más d, lo comparo con n2 más d, comparar las representaciones es lo mismo que comparar los números. Porque se simplifica el d a ambos lados de la desigualdad.

Menos D y N. Pero ¿qué rango? No, no. El rango es de N. No entendí. El cero. Pero a ver. Supongamos que esto es así. Que yo miro los códigos binarios de n1 más d, que es la representación del desplazamiento de n1. Esto es n1, ¿no?

Y esto es n2, la representación. Si yo comparo esto con esto, yo puedo hacer esto en cualquier hipótesis, no importa n. ¿Y qué tiene que ver acá? Estoy hablando en expresiones en base 2 de números que son positivos siempre. La expresión. Esta expresión siempre es positiva y esta expresión siempre es positiva. Yo las puedo comparar. Matemáticamente, si yo hago eso, ¿qué estoy haciendo? Estoy haciendo esta comparación. Y matemáticamente yo puedo eliminar esto. Acá estoy fuera de la representación.

Acá estoy mirando los números, matemáticamente hablando. Puedo eliminar D de ambos lados de la expresión y entonces estoy comparando los números. Sí, N1 y N2 pueden ser negativos perfectamente. No, la representación no puede ser negativa. Ahí va. Pero es esta acá arriba. Yo hice esta comparación. ¿No? Y me dio que la representación de N1 es mayor que la representación de N2. ¿Está? Comparé dos números que son positivos y este me dio más grande que este.

¿Está? Ahora, que esto se cumpla, significa que esto se cumple. Y si esto se cumple, significa que el número representado es mayor que el número representado. Por eso conserva el orden. ¿Se entendió mejor ahora? Vale. ¿Conserva las operaciones? Sí, asterisco. La respuesta es no. Y no importa el asterisco ni nada. No hay asterisco que valga.

La razón la dio el compañero. Sumar la representación de N1 más la representación de N2 equivale matemáticamente a sumar N1 más D más N2 más D. Eso me da N1 más N2, hasta ahí más o menos bien, más D más D. Me sobra una D. O sea, me dio mal. ¿No? Porque la representación de la suma es n1 más n2 más d, de acuerdo a la regla. Y me está dando n1 más n2 más 2d. Eso está mal. Nuevamente, puedo hacer un algoritmo para que las haga las cuentas. No es difícil, se puede hacer.

pero usando directamente la aritmética binaria no tengo suerte, la quedé. ¿De acuerdo?

## 01:40:58 – 01:45:58

¿Sí? Bien. Bueno. Sí. Sí. Estamos viendo acá, supongamos que quiero sumar, acá estas comillas son para decir, son las representaciones de N1, le sumo la representación de N2. Y esto yo aspiraría... signo de pregunta, si es la representación de N1 más N2, que sería mi aspiración. De acuerdo a la regla de construcción de la representación, la representación de N1 es N1 más D y le sumo la representación de N2 que es N2 más D. Esto que me da a nivel de representación, me da...

N1 más N2 más 2D. N1 más N2 más 2D no es la representación de la suma N1 más N2. La representación de la suma N1 más N2 es N1 más N2 más D. Una sola. No sé quién preguntó. Sí. ¿Te quedó más claro? Bárbaro. Bueno, vamos ahora a ver complemento A2. Aquí, antes de decir la regla, deberíamos definir qué es complemento A2.

Complemento a 2 es una operación que se hace sobre códigos binarios. El complemento a 2, que se anota como dos rayitas encima de un número, es igual al complemento a 1 más 1. El complemento a 1 se anota como una rayita. Y antes que me empiecen a tirar los tomates, porque dije, vamos a definir complemento a 2 y lo definen en base a complemento a 1, vamos a explicar qué es el complemento a 1. El complemento a 1 es tomar el código binario de n y cambiar, o si quieren permutar, vamos a decir la palabra más correcta, permutar unos por ceros.

Y viceversa. Hacer el complemento a 1 es tomar el código binario que considere, donde hay un 0 pongo un 1, donde hay 1 pongo un 0. Eso es complemento a 1. El complemento a 2 es hacer eso, el complemento a 1, y sumarle 1. Vamos a dar algunos ejemplos. Vamos a hallar el complemento A1 de 0011. Vamos a hallar el complemento A2. Y entonces tenemos que primero asar el complemento A1 de 0011. ¿Cuál es el complemento A1 de 0011?

1100. Y tengo que sumarle 1. Y esto me da 1, 0, 1, 1. Vamos a llevar el complemento a 2 de 1, 1, 0, 1. ¿Cómo es? Primero tengo que hacer el complemento a 1 de 1, 1, 0, 1. ¿Cuánto es? 0, 0, 1, 0. Le sumo 1 y me da 1, 1, 0, 0. ¿Qué propiedad interesante ya estamos viendo que ustedes pueden demostrar y generalizar?

Que aplicado dos veces da lo mismo. O sea, el complemento a 2 del complemento a 2 da la identidad.

## 01:46:01 – 01:51:01

Vamos a ver algún otro ejemplo. Vamos a ver, no sé, por ejemplo, el 0001 complemento a 2. Esto es 1110 más 1, da 1111. Pará, pará, pará. Estamos haciendo recién, viendo cómo se hace el complemento a O. Después vamos a ver cómo se representa. Ah, siempre me quedo con los n bits. Siempre estoy hablando de los n bits, siempre. Uno, te da todo cero. ¿Sí? O sea, siempre me estoy considerando los bits correspondientes, en este caso, 4 bits.

Siempre me quedo con eso. ¿Algún otro ejemplo? A ver, vamos a ver. Otro ejemplo por acá. Vamos a hacer el de, por ejemplo, el 1, 1, 0, 0. complemento a 2 esto es 0, 0 ah ya lo hice no, vamos a hacer el 1, 0, 1, 0 complemento a 2 da 0, 1, 0, 1 más 1 da 0 me llevo 1, 1, 1, 0 Un par de observaciones.

La primera. ¿Cuánto es este número leído como si estuviera en base 2? 3. ¿Cuál es este número, subcomplemento a 2, leído en base 2? 13. Bien. Este es 13 y este es 3, ¿no? Este es el 1. Este es el 15.

Este es el 10. Este es el 6. ¿Qué es lo que observan? En este caso, el número y su complemento a 2 suman 16 siempre. ¿Y qué es 16? Para este caso, 2 al número de bits. Acá estoy usando 4 bits. La suma de un número y su complemento a 2 siempre da 2 a la n. Y esto también es cierto siempre. No fue casualidad que me dio. Y antes de pasar a la regla de cómo se codifican complementos a 2, cómo se representan complementos a 2, vamos a ver que hay una forma más sencilla de pasar a complemento a dos un número.

Es una regla mnemotécnica que básicamente dice, para pasar este número a complemento a dos, yo lo que hago es comienzo de derecha a izquierda y copio hasta encontrar el primer uno, que lo copio. Y luego cambio unos por ceros y ceros por unos. Copio hasta encontrar el primer 1. 0, 1. Encontré el primer 1. A partir de ahí cambio ceros por unos. Eso es para los que quieran hacerlo rápido. De no tener que hacer el complemento y después sumar.

Complemento a 1 y sumar. ¿Ok? Bien. Y ahora sí, vamos a la regla. ¿Cómo se representa? También distingue dos casos. Si es positivo... se representa por su

## 01:51:04 – 01:56:04

expresión en base 2. Y si es negativo, se representa por la expresión en base 2 de su complemento a 2. Perdón, en realidad está mal dicho eso. Es su expresión en base 2 complemento a 2. Esa es la regla para representar números en base, digo, en complemento a 2. Y entonces vamos a intentar... ¿Qué? Calma, calma, calma. Vamos a poco. Primeramente vamos a encontrar el rango.

Para encontrar el rango no es tan sencillo y capaz que ponemos un ejemplo para visualizarlo mejor. Vamos a poner un ejemplo. Sencillito de 4 bits. Bueno, la cuestión acá es cómo darnos cuenta si esto son positivos o negativos. Una forma de darse cuenta es que normalmente, ¿qué va a pasar con los negativos? Sí. Sí.

normalmente van a tener el bit más significativo en 1. Hay alguna excepción posible que después se arregle por convención. Pero pensemos, por ejemplo, ¿cuál es el complemento a 2 de 1? Por la regla que acabo de decir, mnemotécnica, pongo el 1 y después cambio ceros por 1. Me queda 1, 1, 1, 1 en este caso. Esto es el de allá abajo. O sea, este es el menos 1. Lo cual es coherente porque si aplico el complemento a 2, de menos 1 me da 1. Por lo que dijimos recién. Bien.

Lo mismo es, ¿cuál sería el complemento a 2 de 0, 0, 1, 0?, Va a dar 1, 1, 1, 0, que es este. No es muy difícil ver que esto es menos 3, que esto es menos 4, que esto es menos 5, que esto es menos 6, que esto es menos 7. ¿Cuál se complementa a 0 de 0? 0, con lo cual 0, no hay problema. Entonces, esto sería el 0, sería el 1, el 2, el 3, el 4, el 5, el 6. ¿Y qué pasa con el 7?

## 01:56:04 – 02:01:08

¿Y qué pasa con el 1, 0, 0, 0? Que es el 8, ¿no? ¿Cuál es el complemento a 1 del 8? El complemento a 2. El mismo. El mismo. O sea que en 4 bits, que es mi ejemplo, el 1, 0, 0, 0 podría ser o la representación del 8 o la representación del menos 8. ¿Por qué? Estrictamente hablando, no es lo correcto, sino que es lo que conviene. Porque las dos son correctas.

O sea, está bien, podría ser el 8, pero no que me conviene. ¿Por qué no me conviene que sea el 8? Y sí me conviene que sea el menos 8. Exactamente. Así todos los negativos tienen el bit más significativo en uno, que fue lo que adelantó el compañero, que dije queda cierto, pero con algún matiz. Y el matiz es que por convención, en este caso, el menos 8 es menos 8 y no 8. Es el código binario. Entonces, ahora viendo cómo se construye y cómo se resuelve ese detalle de que hay uno que podría ser indistintamente de una u otra categoría, ¿cómo queda el rango?

¿Cuál es el más negativo que puedo representar? Menos 2 elevado a la n menos 1. Sí. Sí. Menos 2 elevado a la n menos 1. ¿Y el más grande, más positivo? 2 elevado a la n menos 1 menos 1. Aplicado para n igual 4 es menos 8, menor o igual que n, menor o igual que 7. ¿Ok? Bien. ¿Cuántas representaciones del 0 tenemos? Una sola, porque además, por suerte, su complemento a 2 es mismo 0.

O sea que no hay forma que no dé 0. ¿Conserva el orden? No. Acá se ve clarito, ¿no? O sea, de vuelta tenemos el mismo problema. Los negativos tienen el bit más significativo en 1, con lo cual nunca va a conservar el orden. ¿Conserva las operaciones? Sí. La suma sí. El compañero se ve que vio la película y ya conoce el nombre del asesino. ¿Por qué?

Bien, con lo del círculo. Perfecto, sí. Está bien el razonamiento, es correcto. A ver, no es tan sencillo de ver... Vamos a hacer unas pruebitas para convencernos y después hay una explicación que tiene que ver con el círculo que vos mencionás, que es con la aritmética del módulo. Pero vamos a empezar por decir que sí y vamos a ver algún ejemplo. Vamos a tomar dos números ahí. Por ejemplo, bueno, ojo, sí asterisco, ¿no?

Acá sí vale el asterisco. Mientras el número resulta 2 es representable, ¿no? Porque si no, estamos haciendo trampa. Bien. Parece obvio que 3 más 4, o sea, si yo sumo 0, 0, 1, 1 y 0, 1, 0, 0, me da 0, 1, 1, que da 7. O sea, hacerlo con los positivos está muy fácil, ¿no? Yo dijera, es sí porque sumo 1 y 2 y me da 3 y ya está, vamos a dormir. Ustedes tendrían que decir, no, para el momento vamos a hacer algo un poquito más divertido.

Vamos a sumar 2 negativos, por ejemplo, a ver qué hace. Vamos a sumar menos 2 menos 3 a ver qué da. Y bueno, vamos a hacerlo. 1, 1, 1, 0, 1. O sea, menos 3, que es 1, 1, 0, 1, más menos 2, que es 1, 1, 1, 0. Ah, está complicado porque esto está lleno de 1 por todos lados. Bueno, vamos a ver. 1 más 0 da 1. Me llevo... 0.

0 más 1 da 1. Me llevo 0. 1 más 1 da 0. Me llevo 1. 1 más 1 más 1 da 1. Me llevo 1.

## 02:01:08 – 02:06:09

Me da 1. Ah. 1, 1, 0, 1, 1. Esta cosa. No, no. Perdón. Me tengo que quedar con 4 bits. Me dio 1, 0, 1, 1. ¿Qué es el 1, 0, 1, 1? 1, 0, 1, 1 es el menos 5. Menos 5, efectivamente, es menos 3 más menos 2. Ustedes pueden decir, bueno, pero sumaste dos negativos.

Eso es fácil también. Subimos un negativo y un positivo. A ver qué da. Y bueno, vamos a agarrar el 4 y vamos a sumarle el menos 5, ya que lo tenemos ahí. Entonces es el 0, 1, 0, 0 más el 1, 0, 1, 1. Esto me da 0 más 1, 1. Me llevo 0. 0 más 1, 1, me llevo 0. 0 más 1 más 0 me da 1, me llevo 0. Y 0 más 1 me da 1, me llevo 0. 0.

Y si me quedo con 4, da 1, 1, 1, 1. ¿Qué número es este? Menos 1. Bien. Si quieren, pasamos el resto de la noche hasta la madrugada haciendo todas las combinaciones posibles. Pero van a ver que en cualquier combinación que hagan, funciona. Siempre y cuando, ¿qué? Siempre y cuando me quede con la cantidad de bits de representación. Entonces, valdría. Lo que acaba de explicar el compañero, la afirmación de que sí, esto sí se cumple. Y es más, no solamente conserva la suma, o sea, Sino también que conserva la multiplicación.

Bueno, acá está medio complicado porque, claro, rápidamente me voy de rango, ¿no? Hacer entre 2 positivos, que no se vaya de rango, también de vuelta. No hay que decir que es muy fácil. Hagamos entre 2 negativos. Vamos a multiplicar menos 3 por menos 2. Menos 3, habíamos dicho, es el 1, 1, 0, 1. Y menos 2 es el 1, 1, 1, 0. Y vamos a hacer la multiplicación. La multiplicación se hace igual que nos enseñaron en la escuela para hacer un decimal, solamente que en binario.

Es 0 por todo esto, voy a dar 0, 0, 0, 0. Es mucho más aburrida que la escuela porque no hay que hacer más nada que copiar, o poner 0 o copiar. Porque si hago 1 por todo esto, me va a dar exactamente todo eso. O sea que me va a dar 1, 0, 1, 0. Y si hago 1 por todo esto, me va a dar de vuelta lo mismo, que es 1, 0, 1, 1. Y otra vez lo mismo, 1, 0, 1, 1. Si sumo me da 0, 1, 1, 1 más 1 me da 0, me llevo 1. Acá me da 1, me llevo 1, 1 más 1 me da 1, me llevo 1. Y acá da esto.

Si me quedo con los 4 bits de la representación, ¿qué número dio? Me dio 6. ¿Cuánto tiene que dar? 6. Funcionó. Y funcionó no solamente porque yo elegí los números, sino porque funciona. Y la razón está por

## 02:06:10 – 02:10:11

lo que el compañero describió como el, ¿cómo dijiste? ¿El círculo? No, no, ¿cómo dijiste vos? ¿El círculo? ¿El círculo? Que en realidad, la observación que yo les hice hacer cuando hoy decíamos que el complemento a 2 más el original siempre da 2 a la 16, o sea, 16 queda 2 a la 4, queda 2 al número de bits de representación, se puede demostrar, de hecho en las notas hay una especie de demostración o mostración, Que la aritmética complementa 2, o sea, la aritmética binaria aplicada a la representación complementa 2, equivale a la aritmética del módulo. ¿Se acuerdan de la aritmética del módulo?

El módulo se entiende por la resta de división entera. Y se acuerdan que la resta de división entera tenía propiedades que si yo sumaba los restos y aplicaba el módulo de vuelta, me quedaba bien. Y lo mismo para la multiplicación. Siempre hay que aplicar el módulo... entonces los resultados serán coherentes. Bueno, el complemento A2, usando la aritmética binaria, te da la aritmética del módulo. Es equivalente y, por lo tanto, conserva la suma y conserva la multiplicación. ¿Ok? Sin embargo, les tengo que decir que les acabo de mentir.

Y ustedes se preguntarán, bueno, pero acabas de decir que hay una demostración de que coincide con la aritmética de Moulo y si la aritmética de Moulo se sabía que conserva la multiplicación. Pero efectivamente las computadoras en su hardware, usando la aritmética binaria, no conservan la multiplicación de complemento a dos, o sea, de enteros con signos representados en complemento a dos. Y la razón... No es que no se cubra esta propiedad, sino que todas las implementaciones, por lo menos hasta las máquinas de 32 bits, hacen que la multiplicación se dé el resultado en 2n bits. Es en el doble del tamaño de la representación de los operandos. Y si ustedes observan, claramente, si yo le agrego los restantes bits, lo que da es cualquier cosa.

¿Y por qué piensan ustedes que se hace eso? Y bueno, cuando multiplico números es bastante factible que rápidamente me vaya de rango. Entonces, para dar la posibilidad de no perder precisión en las cuentas y poder tener una precisión extendida para poder realizar cálculos más precisos, las multiplicaciones se entregan, el hardware las entrega en 12 N bits, con lo cual pierdo la propiedad del módulo. Y si pierdo la propiedad del módulo, ya la aritmética del módulo no funciona. Deja de haber el resto, sino que me quedo con el número completo y ahí no tengo suerte.

¿OK? Bien. La clase que viene vamos a tratar de entender cómo darnos cuenta cuándo me voy de representación. Porque, ¿qué pasa? Hasta ahora yo hice ejemplos en los cuales está todo bien, el resultado siempre entró en la representación. Pero, ¿qué sucede si yo opero con dos números que a priori no sé si van a resultar en la representación o no, sumándolos? Bueno, la vez que viene vamos a hacer eso y algunos otros tipos de datos que nos faltan. Nos vemos el viernes.
