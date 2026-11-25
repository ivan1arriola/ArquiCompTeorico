---
id: "T06_2014_clase_16_cpu_3"
curso: "Arquitectura de Computadoras"
categoria: "por_tema"
tema_codigo: "T06"
tema: "Máquina lógica general, Von Neumann, CPU e instrucciones"
tipo: "teorico_2014"
anio: 2014
numero: 16
titulo: "Clase 2014 #16: CPU III"
duracion: "02:07:22"
fragmentos: 26
subtitulos: 1705
palabras: 12159
fuente_vtt: "OpenFING/Teorico_2014/vtt_originales/2014_clase_16_cpu_3.vtt"
archivo_jsonl: "OpenFING/Teorico_2014/2014_clase_16_cpu_3_fragmentos.jsonl"
---

# Clase 2014 #16: CPU III (2014)

- **Tema:** T06 — Máquina lógica general, Von Neumann, CPU e instrucciones
- **Tipo:** Clase teórica (2014) | **Año:** 2014 | **Duración:** `02:07:22` | **Fragmentos:** 26 | **Palabras:** 12159
- **VTT original:** `OpenFING/Teorico_2014/vtt_originales/2014_clase_16_cpu_3.vtt` | **JSONL RAG:** `OpenFING/Teorico_2014/2014_clase_16_cpu_3_fragmentos.jsonl`

> **Nota para agentes de IA:** Transcripción automática depurada en párrafos sin invención ni corrección académica del texto hablado. Contrastar términos técnicos contra `02_Apuntes_Teoricos/` y citar `id` + marca temporal.

## Índice de bloques (5 min)

| Bloque | Rango | Palabras | Inicio texto |
|---:|---|---:|---|
| `p001` | `00:00:19 – 00:05:20` | 574 | La preocupación es porque hoy vamos a tratar un tema que es leíble en las n... |
| `p002` | `00:05:20 – 00:10:25` | 526 | de la jerarquía de memoria que vamos a ver más al final. Ahora vamos a volv... |
| `p003` | `00:10:25 – 00:15:27` | 547 | Bueno, la palabra... tienen significado de que estos tipos de sistemas de i... |
| `p004` | `00:15:28 – 00:20:36` | 460 | Es un conjunto también de señales, señales booleanas, que están en definiti... |
| `p005` | `00:20:36 – 00:25:36` | 537 | o sin entrar el PCI compacto, que ese es otro todavía. Pero además del PCI ... |
| `p006` | `00:25:36 – 00:30:38` | 497 | así, hay un protocolo de quién se senta a cada lado y todo eso, todo está e... |
| `p007` | `00:30:42 – 00:35:44` | 457 | y siempre los demás... son esclavos en la transacción. Quiere decir que hay... |
| `p008` | `00:35:44 – 00:40:44` | 390 | dos o más entidades por el acceso al uso del bus. Entonces, este mecanismo ... |
| `p009` | `00:40:46 – 00:45:49` | 506 | sin que participara la CPU. Esa es la idea de los arbitrajes distribuidos. ... |
| `p010` | `00:45:50 – 00:50:56` | 526 | no dejo que participe el que ganó, los otros van a poder acceder al bus has... |
| `p011` | `00:50:56 – 00:55:54` | 405 | vamos a ver que también conecta discos, son buses externos. Porque por más ... |
| `p012` | `00:55:57 – 01:01:01` | 510 | cuando ese bus, que era usado por las computadoras tipo XT, que era un bus ... |
| `p013` | `01:01:02 – 01:06:00` | 505 | distintas necesidades. Yo saco al mercado una máquina que no tiene una tarj... |
| `p014` | `01:06:06 – 01:11:07` | 497 | El lot claramente era distinto, totalmente distinto del bus ISA, o sea, no ... |
| `p015` | `01:11:10 – 01:16:09` | 497 | Bueno, algún otro ejemplo de bus para que... Pasó que siempre buscando aume... |
| `p016` | `01:16:10 – 01:21:11` | 405 | casi computadoras con AGP al día de hoy. Bueno. Después hubo otros buses en... |
| `p017` | `01:21:18 – 01:26:20` | 404 | Y también se usa la entrada-salida para los sistemas de comunicación. Y acá... |
| `p018` | `01:26:20 – 01:30:29` | 398 | de Von Neumann, digamos, este esquema era el que tenían las impresoras, por... |
| `p019` | `01:31:23 – 01:36:24` | 346 | Esto que está acá es una interfase. En este caso... La inteligencia del per... |
| `p020` | `01:36:24 – 01:41:26` | 501 | Algo que adapte la parte mecánica, la parte eléctrica y el protocolo de com... |
| `p021` | `01:41:26 – 01:46:26` | 491 | cualquiera que se rompa. Hasta hace un tiempo, la forma de hacer raíz y la ... |
| `p022` | `01:46:26 – 01:51:26` | 563 | Había un motor para hacer girar el plato, había un motor, un motor llamado ... |
| `p023` | `01:51:28 – 01:56:32` | 411 | O a través de registros. ¿Qué son los registros de entrada-salida? Los regi... |
| `p024` | `01:56:33 – 02:01:35` | 501 | ¿Por qué es eso? Bueno, porque una razón histórica del diseño de Intel hizo... |
| `p025` | `02:01:35 – 02:06:38` | 579 | Bueno, porque en realidad... No lo pienses como memoria, piénselo como una ... |
| `p026` | `02:06:38 – 02:07:22` | 126 | salida típico, van a encontrar estas funciones disponibles. O sea, un regis... |

---
## 00:00:19 – 00:05:20

La preocupación es porque hoy vamos a tratar un tema que es leíble en las notas, no tiene demasiadas dificultades. A partir del día lunes arrancamos uno de los temas complejos. ¿Se acuerdan cuando empezamos a presentar esta materia? Dijimos que había dos temas complicados. ¿Alguien se acuerda cuáles eran? Reparación interna de datos, que ya lo dimos al principio, e interrupciones. Bueno, a partir del lunes vemos interrupciones.

Con lo cual, yo les sugiero que vengan, primero ustedes, y que además les avisen a los compañeros que no están el día de hoy acá, que traten de venir especialmente porque es la oportunidad de hacer preguntas y sacarse las dudas que puedan tener. Porque al igual que el tema... Al igual que el tema de representación interna de datos, el tema de interrupciones tiene la dificultad adicional que parece fácil. En realidad no hay mucho que decir. Es un tema muy conceptual. Es un tema que... Solo va a ser muy difícil que me entiendas.

O sea, si nadie de otros lo explica... Es realmente complejo de asimilar. Pero bueno, hoy es hoy. Y en definitiva, volviendo de este receso, ustedes avanzaron con Gustavo hasta terminar lo que es organización del CPU. Ustedes vieron, si no me equivoco, toda parte de microprogramación. Nosotros hemos llegado en la última clase que estuvieron conmigo hasta ver cómo estaba construido el ejemplo que tomamos aquí en el curso, que es el de Tanning Bound, la famosa arquitectura organización MIC-1.

Y se acuerda que habíamos visto los distintos componentes, los registros, la luz. Y bueno, la unidad de control estaba por allí. Y luego con Gustavo vieron concretamente la implementación microprogramada, que es la que propone Tannemann para esa arquitectura, que, digamos, tiene la ventaja de estar documentada, hay un libro que, o más de un libro, no lea que lo tiene, tiene la ventaja de ser simple, tiene la ventaja, digamos... de naturales estructuras demasiado complejas para la cual se puede dar en un curso introductorio. Tiene la desventaja de que es media trucosa, por decirlo así.

La forma que decodifica es realmente rara. Ustedes no piensen que eso que hace BIC1 para decodificar una instrucción es lo que se hace en la práctica, en la realidad. Nada que ver. Eso de andar shifteando y mirando el bit más significativo con el signo, el halo, no sé qué, y definiendo los altos de las microinstrucciones en función de eso, Nadie lo hace. Solamente está CPU educativa, por decirlo así. Que bueno. De ese punto, digamos, en todo caso, enseña cosas que no se corresponden con la práctica real.

Pero, en fin. Bueno. Con las microinstrucciones, la microprogramación, todo eso que vieron la vez pasada, cerramos el paréntesis que habíamos abierto. Dejá abierto, por favor, porque si no va a haber ruido infernal de puertas abriéndose. Cerramos ese paréntesis que dijimos que íbamos a tener de ir hacia adentro de la CPU, ir hacia la interna para ver cómo es que armábamos los componentes, los bloques constitutivos de la CPU, Y ahora volvemos a trabajar sobre la macroarquitectura, sobre la arquitectura que el programador ve.

Volvemos a retomar, digamos, la aproximación que habíamos comenzado cuando llegamos a definir la arquitectura de Von Neumann y que es la que nos va a acompañar de aquí en más en lo que es el resto del curso. Entonces... Salgan algunos detalles de cómo se implementan cosas como el pipeline, cosas

## 00:05:20 – 00:10:25

de la jerarquía de memoria que vamos a ver más al final. Ahora vamos a volver a los elementos constitutivos de la arquitectura de Von Neumann. Y se acuerdan que la arquitectura de Von Neumann definía para una computadora tres grandes bloques, tres grandes subsistemas. ¿Cuáles eran? ¿La memoria? ¿La memoria? CPU y la entrada-salida. Perfecto. Ya vimos la memoria en su momento, ya vimos la CPU en su momento, o sea, en las últimas clases estuvimos viendo la CPU, nos queda para ver entrada-salida.

Y efectivamente de eso se trata el tema de hoy. Entonces recordemos el diagrama. CPU. Memoria. ¿Cuál es la función... que en la arquitectura de Von Neumann y en general en cualquier otra arquitectura que uno pudiera imaginarse, tiene este subsistema de entrada-salida. ¿Qué es lo que hace la entrada-salida? Interacción con el usuario. Exacto.

Interacción con el usuario, con el mundo exterior, digamos. Estrictamente hablando, la entrada-salida no participa de la ejecución de los programas. Los programas podrían ser autocontenidos entre la CPU y la memoria. Yo voy a buscar instrucciones, las ejecuto, computo resultados, los guardo en la memoria y así todo el mundo felices. El programa termina, hace todo el procesamiento de los datos que están en la memoria y transforma o, digamos, cambia la memoria por otros valores, o sea, altera el contenido de la memoria para que el programa... para que esa porción de memoria refleje el resultado del programa, que es la manipulación de la información que estaba almacenado previamente.

Hasta ahí, nada. CPU, memoria. ¿Pero qué pasa? Como decíamos, las computadoras, el objetivo es usarlas. Y para usar las computadoras necesito interactuar con ellas. Los humanos necesitamos interactuar con ellas, con lo cual... Mientras los seres humanos no desarrollemos habilidades que nos permitan, digamos, interpretar directamente las señales eléctricas que funcionan o que circulan dentro de una computadora, vamos a precisar de un transductor, algo que me pase de, digamos, un ambiente al otro, el ambiente...

de la electrónica, ese ambiente que eventualmente en el futuro será la óptica, pero que por ahora es electrónica, a un ambiente donde tengamos elementos que puedan interactuar, por ejemplo, con los sentidos del ser humano, o sea, con la vista en particular, eventualmente con el oído, y que a su vez nos permitan, mediante algún dispositivo mecánico poder nosotros a su vez afectar a la computadora. Eso es lo que es responsabilidad de la entrada-salida. Entonces, antes de entrar, antes de avanzar más sobre la cómo es que vamos a, desde la programación, desde lo que podríamos decir, la visión que tiene el programador de bajo nivel, del lenguaje de máquina, de la entrada y salida, antes de definir cómo es que vamos a comunicarnos a nivel de programación con ese subsistema, conviene detenernos en algo que hasta ahora no hemos profundizado, que es el sistema de interconexión.

O sea, los tres subsistemas, CPU, memoria y entrada y salida, están interconectados por estas flechas del diagrama. Bueno, ¿qué son estas flechas? Esas flechas son los... es el bus o buses. Aquí a veces se usa el singular o se usa el plural. ¿Por qué se llama bus?

## 00:10:25 – 00:15:27

Bueno, la palabra... tienen significado de que estos tipos de sistemas de interconexión, que básicamente lo que hacen es permitir el flujo de las señales eléctricas y por tanto el flujo de los bits de la información que está representada en señales eléctricas, entran a distintas partes de la computadora. Y como en definitiva, estas conexiones adoptan muchas veces la forma de o líneas o lo que sea, conectores, conductores, que recorren todos los componentes, de ahí reciben el nombre de bus. Es algo que recorre todas las partes de la computadora para lograr interconectarlo. A su vez, este bus de interconexión de los subsistemas de la computadora puede separarse en tres buses o en tres sub-buses, como quieran verlo.

Entonces, tenemos un bus de dirección, tenemos un bus de datos y tenemos un bus de control. Uno puede modelizar que sobre este bus, en realidad sobre este conjunto de buses, el bus de dirección, de datos y de control, van a ocurrir transacciones que consisten en intercambio de información, en pasaje de bits de un subsistema o de un elemento, de un componente de la computadora a otro. O sea, en el buzo ocurren transferencias de información, ocurren transacciones que consisten en mover cierto número de bits de un lado hacia otro.

¿OK? Entonces, a partir de ese modelo, a partir de esa consideración de, bueno, ¿para qué sirve esto? ¿Para qué se usa? El bus de dirección lo que establece es la identificación de dónde va a ocurrir esa transacción. O sea, identifica el lugar físico en uno de los dos participantes de la transacción donde va a ocurrir la transacción. En general, en las transacciones que ocurren en estos buses, en las transferencias que ocurren en estos buses, las dos entidades que participan, porque si hay comunicación, obviamente hay dos extremos de comunicación, uno es el que controla en ese momento la transacción y otro es el que la obedece las órdenes.

O sea, hay en cada transacción, en cada instante, cuando ocurre una transacción de transferencia, una relación jerárquica. Uno es el que controla la comunicación y otro es pasivo en esa transacción. Lo cual no quiere decir que esa relación no sea inversa en otro caso. En principio, en cada transacción ocurre eso. Entonces, el que controla la transición en el bus de direcciones indica el lugar dentro del otro subsistema donde quiere hacer la transacción. La dirección donde quiere leer o escribir información, que son básicamente las dos transferencias posibles. La transferencia puede ser en un sentido o en el otro. Puedo intentar leer información desde la entidad...

que se llama esclavo en esa relación a la entidad maestra, la entidad que controla la transacción, o puedo querer escribir, con lo cual la transferencia es desde el que controla la transacción a quien es controlado en la misma. Entonces, el bus de direcciones lo que establece es la dirección de donde se va a hacer esa transferencia. ¿Qué es el bus de datos? El bus de datos son las líneas, los conductores de información, de señales eléctricas, que en definitiva permiten llevar información, por el cual va a circular esa información que va a ser movida de un lado a otro. Y el bus de control, en definitiva, lo que es...

## 00:15:28 – 00:20:36

Es un conjunto también de señales, señales booleanas, que están en definitiva implementadas como señales eléctricas, que hacen, justamente como el nombre lo dice, el control de la comunicación. Por ejemplo, el control más básico es el que dice en qué sentido es la transferencia, si va a ir como escritura o como lectura. Es una línea de control que se llama típicamente read-write. Ya lo habíamos visto para las memorias. ¿Se acuerdan de la entrada de ReadWrite que tienen las memorias RAM? Bueno, eso cuando la memoria RAM está conectada a la CPU, esa entrada va conectado a una de las tantas señales de control que la CPU tiene para manejar la transacción. Bien, en buses más complejos hay...

Pedidos de interrupción, hay cosas que vamos a ver más adelante. Otorgamiento de interrupción, pedido de acceso al bus, otorgamiento del acceso al bus. No sé, bueno. Otra cantidad de cosas que pueden haber o que pueden ser requeridos para controlar la transacción que ocurre en esa transferencia de información que se desarrolla utilizando el bus de interconexión. ¿OK? ¿Sí? ¿Estamos de acuerdo? Bien. Los buses también fueron pensados o fueron diseñados para permitir expandir los sistemas, para poder agregar cosas.

circuitos agregando tarjetas, agregando placas de circuito a una computadora. Por eso, un bus, para ser definido, para ser especificado, las características que definen un bus y permiten decir, bueno, esta parte o este banco de memoria, esta CPU o esta... unidad de disco, no sé qué, no importa, piensen en cualquier disparate, funciona en este bus porque sigue estas reglas, sigue esta especificación. La especificación de un bus tiene tres elementos básicos. tiene una especificación mecánica, una especificación eléctrica y una especificación de protocolo de comunicación.

Bien. ¿Qué es la especificación mecánica del bus? es la que tiene que ver con los conectores, con la forma que se conecta un circuito que quiere insertarse en ese sistema de uso. Entonces ahí estarán definidas las características mecánicas de los contactos del conector, qué dimensión tiene, cuántos pinitos tiene, cuántas patitas tiene, De qué tamaño son, de qué forma, si son cilíndricas, si son chatas, si son... De lo que sea. Para ir fijando ideas. ¿Ustedes conocen algún bus?

No me digan el 192 y esas cosas, no. Bus de computadoras. PCI. PCI. ¿No? ¿No? Ustedes saben, ya les adelanto, que hay muchos PCI. Está el PCI original y está el PCI Express. Si yo compro una tarjeta PCI, ¿estoy seguro que la puedo usar en mi computadora? No. ¿Por qué?

¿Qué me tengo que fijar? Bueno, que la placa tenga PCI, pero no solamente eso. Ustedes deben saber qué PCI tiene, ¿no? Si es PCI del viejo, por decirlo así, el PCI 1.0, 2.0, o si es PCI Express,

## 00:20:36 – 00:25:36

o sin entrar el PCI compacto, que ese es otro todavía. Pero además del PCI Express, ¿cuántas variantes tiene? Cuatro. El X1, el X4, el X8, el X6. Y si yo compro una tarjeta X16 y mi motherboard, mi computadora, no tiene un slot, un conector para eso, no, no funciona. Entonces, ese conector que está en la placa madre de la computadora es parte de la especificación del bus PCI. Si mi tarjeta no tiene la forma adecuada para insertarse en ese conector, no voy a poder enchufarla.

Por tanto, el conector es parte del diseño, es parte de la especificación técnica del bus, PCI o cualquier otro bus que haya en la vuelta. Bien, también tenemos que un bus está caracterizado, está especificado por una especificación eléctrica. ¿Qué quiere decir esto? Bueno, ustedes saben que los bits, los unos y los ceros, son llevados a señales eléctricas. Típicamente, el valor cero de un bit se representa por un potencial eléctrico cero.

Típicamente. Pero el 1, hace años se representaba con 5 volts de potencial eléctrico. Pero también ahora hay de 3,3 volts. hoy hay de 1,7. O incluso podría ser el caso que en realidad no use diferencia de potencial para representar los bits, sino que use corriente o diferencial de corriente. Entonces, si yo tengo un bus, por más que el conector sea el mismo y yo pudiera enchufarlo, normalmente los diseños se hacen para que no pase eso, para no romper nada, presuponiendo eso, si el bit en 1 se representa... con 1,7 volt en mi tarjeta y en 5 volt en la motherboard, tampoco va a funcionar, porque no va a entender que eso es un 1.

Peor si la tarjeta madre, digamos, trabaja en potencial eléctrico y la tarjeta hija trabaja en corriente. Ahí no tiene nada que ver. También... Parte de esa especificación eléctrica es la frecuencia de reloj a la cual se trabaja. ¿Se acuerdan que nosotros dijimos todos estos sistemas que vamos a trabajar son sincrónicos? Hay un reloj que marca la cadencia con que ocurren las cosas. El reloj al cual trabaja el bus no tiene por qué ser el mismo reloj al cual trabaja el CPU o el resto del sistema. Y cada bus tiene una o más frecuencias de reloj posibles de trabajo.

Nuevamente, mi tarjeta hija tiene que ser consistente con la frecuencia de reloj que trabaja la computadora en la cual voy a insertarla. Si no, eso no funciona. Entonces, un conector, los elementos eléctricos de representación de los bits y la frecuencia de trabajo son parte de la especificación de un bus. Y también es parte muy importante de la especificación de un bus el protocolo de comunicación. ¿Qué es un protocolo? Sí, sí. ¿En qué otra rama de la actividad humana, de la actividad social, hay protocolo? En la formal.

En particular, en las relaciones internacionales, por ejemplo, ¿no? O en los actos públicos o en las ceremonias públicas, por decirlo así. Hay un protocolo que cuando se saludan dos presidentes de dos estados... Uno recibe a otro, hay cierto protocolo de quién saluda primero, cómo es la cosa. Cuando se sientan en un organismo internacional los presidentes en un evento

## 00:25:36 – 00:30:38

así, hay un protocolo de quién se senta a cada lado y todo eso, todo está establecido. Porque en efectiva un protocolo es un conjunto de reglas. Es un conjunto de reglas que hay que seguir para hacer determinada cosa. Por ejemplo, para, digamos, dialogar a nivel internacional, dos países tienen que seguir un protocolo aceptado internacionalmente de respeto a ciertas costumbres que son universalmente aceptadas. Bueno, ese conjunto de reglas, acá son un conjunto de reglas de comunicación. ¿Y qué busca este conjunto de reglas? Permitir que esa transferencia que dijimos tiene que ocurrir, ocurra.

Este conjunto de reglas incluyen... distintos elementos de cómo se indica el comienzo de una transacción, cómo se indica que terminó, cómo se indica alguna situación de error, cómo se recuperan los errores, bla, bla, bla. Hay muchas cosas. Pero una característica muy importante que define o clasifica o separa los buses en distintos tipos, es lo que se llama el acceso al bus. ¿Cómo está resuelto el problema del acceso al bus? O si quieren, el acceso, algo más, un paso anterior es, ¿cómo se resuelve el control del bus?

¿Quién controla el bus en la transacción? Sí. Sí, se considera un bus de memoria. Es forzar un poquito la definición. Entra la definición porque tiene una definición mecánica, un slot, tiene una definición eléctrica y el protocolo de comunicación es bastante básico. Pero podés decir que es un bus. El bus interno, bus de memoria. Ahora, más adelante vamos a ver distintos tipos de buses. Son buses, sí, también, pero tienen otra característica que vamos a ver más dentro de un rato.

Pero sí son buses. El ID no tanto, pero el ATA sí. Bien, estábamos en que un aspecto importante de ese conjunto de reglas de comunicación es ¿Quién controla el bus? Habíamos dicho que en cada momento, en cada transferencia, hay una parte, hay una de las dos partes que interviene en la transferencia, que controla la comunicación y la otra es controlada, digamos, durante la transacción. Pero eso no tiene por qué ser así siempre. Y entonces, un problema que se plantea es, bueno, ¿cómo se resuelven los conflictos en función de si hay muchas entidades que quieren usar el bus? Porque claramente, si muchas quieren usar el bus, solo una puede usarlo en cada momento.

Entonces ahí tenemos una situación en la cual hay que resolver. Entonces, en función de alguna manera de cómo es este protocolo de comunicación y en particular de cómo es que se encara la resolución del control del bus, es que aparece una primera clasificación clínica. de los buses. Esta primera clasificación separa a los buses en dos tipos. Los buses simples o los buses llamados inteligentes. El bus simple, como su nombre lo sugiere, igual que la redundancia, es simple. ¿En qué sentido?

Y bueno, no llega a tener el problema. En un bus simple hay una situación continua jerárquica. Son buses en los cuales siempre hay un maestro

## 00:30:42 – 00:35:44

y siempre los demás... son esclavos en la transacción. Quiere decir que hay una entidad única que siempre controla todas las transferencias que ocurren en el bus. Todos los demás subsistemas solo pueden hacer transacciones con el maestro, con esa entidad principal, y si necesitan transferir entre ellos, Tienen que hacerlo con la intervención del maestro. O sea, no tienen capacidad propia de controlar la comunicación. Hay una sola entidad que controla todo.

Bien. En estos casos, en estos sistemas, cuando nos hablamos en la computadora, ¿quién piensan ustedes que sería el candidato natural para ser el maestro del buzo? ¿Qué? La CPU. Sí. En la computadora, después tenés así un sistema de discos donde tenés más de un disco colgado en un controlador. Por eso después vamos a ver por qué se llama maestro y esclavo en los discos. A ver, en la comunicación esta, en los buses, especialmente en este bus que estamos hablando acá, parece razonable que quien controle la comunicación dentro de la computadora sea la CPU, que es el cerebro, por decirlo así, de la computadora, es la entidad, el subsistema que...

Responsable de ejecutar los programas, con lo cual parece razonable que sea quien además controle el bus. Bien. En los buses inteligentes no existe un único maestro. Acá en el simple este señor es único y es la CPU. ¿De acuerdo? En los buses inteligentes no hay un único maestro. Cualquier entidad que esté conectada al bus puede controlar una comunicación, puede tener iniciativa para realizar una transferencia. Entonces, en estos buses aparece el problema adicional.

¿Cuál? ¿Qué pasa en estos buses que no pasaban en el anterior? Exacto. Podemos tener un conflicto de intereses. Una competencia por el uso del bus. Hay dos entidades, o más, que en el mismo tiempo necesitan hacer uso del bus. Y la pregunta que hay que resolver es... En ese caso, ¿quién es que hace uso de luz? Porque recuerden que en cada transferencia solamente puede haber un maestro, que es el que controla la transferencia.

Si yo quiero que hay, yo tengo dos o tres o más, digamos, entidades que quieren ser maestro de luz, no puede haber más de un maestro que controle luz, porque si no... ¿Quién definiría el sentido? ¿Quién definiría la dirección? No se puede. Entonces hay un problema que, al igual que cuando tenemos conflictos internacionales, los protocolos internacionales que dicen respecto a cómo se resuelven los conflictos internacionales. Llamamos un tercero. ¿Y el tercero cómo se llama? ¿Cómo se denomina?

Un árbitro, exactamente. Entonces, los buses inteligentes tienen arbitraje. El arbitraje es un protocolo, o sea, un conjunto de reglas que define cómo va a resolverse ese conflicto, cómo se va a resolver la contienda entre

## 00:35:44 – 00:40:44

dos o más entidades por el acceso al uso del bus. Entonces, este mecanismo de arbitraje tiene que estar presente en todos los buses inteligentes. Y se distinguen dos tipos básicos de arbitraje, dos grandes categorías de arbitraje. Centralizado... y distribuir. Sí. Entre las cosas y... Nodos o entidades. Bien. Acabás de explicar...

Bueno, acá el compañero me ahorró parte de la clase, ya explicó uno, pero a la hora de que quede registro para la grabación, vamos a repetirlo. Una solución simple al problema del conflicto de contienda es establezco una entidad árbitro en el sistema. Establezco una jerarquía en el sistema y por tanto, esa jerarquía, esa entidad, ese señor árbitro es el que define todos los conflictos. ¿A ustedes quién pondrían como juez? La CPU. Exacto.

Parece razonable que este juez sea la CPU, el árbitro que está contienda sea la CPU. Entonces la CPU es como el tribunal de la Haya, define y su sentencia es inapelable. Hay dos o tres slots, dos o tres tarjetas en mi computadora y quieren usar el bus, el PCI. Le dicen a la CPU, che... Yo, bueno, vos. Listo. Bueno, pues ahí no es así, pero el ejemplo es para ilustrar cómo funciona. Los distribuidos son algoritmos, son reglas, que permiten resolver la contienda sin que exista una entidad central a la cual consultar.

El problema que tiene esta implementación de arbitraje centralizado es que... ¿Cuál dirían ustedes que es el problema? Sí, digo, ¿qué problema le ven ustedes o qué contra, qué desventaja le ven ustedes al hecho de que el arbitraje sea centralizado? Sí, está ahí. Sí, el SPU dice vos. El problema es que dijimos, los buses simples resuelven simplemente, pero bueno, cualquier dos entidades que quieran hacer una transacción en un bus simple, tienen que hacerlo por la CPU, por ese maestro único.

En los buses inteligentes con arbitraje centralizado, la transacción la pueden hacer entre ellos. pero están consultando la CPU siempre que hay un conflicto. No es exactamente lo mismo, porque en realidad no siempre ocurre la necesidad de tener que consultarla. Pero estás haciendo participar a un tercero que no tendría en principio por qué participar, estás como desgastando un recurso, estás utilizando un recurso que podría estar obviado en el sistema si hubiera un mecanismo de resolución de conflictos entre ellos,

## 00:40:46 – 00:45:49

sin que participara la CPU. Esa es la idea de los arbitrajes distribuidos. La contienda por el bus se resuelve entre los competidores. Hay un algoritmo, hay una regla, un criterio que establece quién triunfa en una competencia por el bus. Y de estos hay dos tipos. El jerárquico y el equitativo. Por ejemplo, un algoritmo distribuido... un algoritmo de arbitraje distribuido bastante sencillo de hacer, es lo que en definitiva también es parte de la propuesta que estaba haciendo el compañero de acá adelante hoy.

Que es, bueno, si hay dos que quieren el bus, el que lo usa es el que tiene el número más chico, el ID o identificador más bajo. O es el no sé qué, pero siempre es el mismo. hay una especie de jerarquía preestablecida por alguna forma, donde se dice, bueno, en caso que compita este con cualquiera de estos, gana este. Si compite este con cualquiera de estos, gana este. O sea, hay una lista ordenada jerárquica. Gana siempre el que esté más alto en la jerarquía. Que típicamente, para simplificarlo, es el número de slots. ¿Qué? Creo que sí, que se apresionamos a lo que estabas pensando vos, que era que gane siempre el que tiene el slot o uno particular, el que está más a la izquierda, el que está más al, no sé, el número o lo que sea.

Bien, este mecanismo tiene uno de los problemas que ustedes mencionaron hoy. ¿Cuál es ese problema? Hoy lo comentaron al pasar el problema. El jerárquico, distribuido jerárquico. ¿Qué pasa si yo coloco una entidad muy consumidora de recursos alto en la jerarquía? Tenés un problema de que las que están más abajo de la jerarquía, si vos tenés altos consumos de jerarquías altas, entonces pueden tener poco acceso al bus. O sea, tienden a generar una distribución del consumo de las cantidades de transferencias disponibles despareja entre las entidades disponibles.

Claro, no solamente depende de la jerarquía, sino también depende de la intensidad de uso que requieren poder combinaciones. Pero si uno colocara todos los elementos más o menos demandantes, tendría a haber una preferencia por la jerarquía. Los algoritmos distribuidos de arbitraje, distribuidos equitativos, lo que buscan es de alguna forma compensar esto. e intentan resolver que no exista esta situación. Un algoritmo distribuido equitativo o cuasi equitativo es una variante del jerárquico que consiste en cuando ocurre una competencia y hay determinados nodos, determinadas entidades participantes, y gana el de mayor jerarquía, de la siguiente vez que, cuando el que ganó libera el bus, terminó la transacción, solo compiten en la siguiente los que habían competido y perdido en la primera.

Entonces, si se fijan, piensan un poco, se dan cuenta que no resuelve del todo el problema, pero tiende a minimizarlo. Porque en realidad, ¿qué pasa? Si yo cada vez hiciera competencia y el que me pidió recién vuelve a pedir, gana de vuelta, gana de vuelta, gana de vuelta, gana de vuelta. En cambio, si yo las siguientes competencias, las siguientes contiendas,

## 00:45:50 – 00:50:56

no dejo que participe el que ganó, los otros van a poder acceder al bus hasta que se terminen los que estaban en cola esperando por eso. Y ahí recién va a poder entrar de vuelta el de mayor jerarquía. Eso, por decirlo así, aplana esa preferencia por el jerarquía. No la elimina, pero la aplana, la diluye. Hay otro mecanismo que también lo que hace es básicamente... tener una especie de identificador pseudo aleatorio y se usa ese identificador pseudo aleatorio como el que gana.

Entonces, al introducir un elemento pseudo aleatorio, se logra también uniformizar el uso del bus. Bien, ¿se entendió hasta acá? ¿Preguntas? Bueno, esta es una de las clasificaciones posibles. Otra clasificación posible es en buses internos o buses externos. Esta clasificación es un poquito... difusa en algunos casos. O sea, hay algunos casos de frontera que a veces es difícil categorizar en la categoría interno o externo.

¿Qué quiere decir esto? Bueno, un bus interno es el que sirve para interconectar elementos que están dentro de la computadora. Mientras que un bus externo es el que permite conectar cosas que están fuera de la computadora. Bien. Entonces, hay situaciones claras. El bus de memoria que ya hablamos hoy, que economiza la CPU con los bancos de memoria, ¿qué es en esta categoría? ¿Interno o externo? Menos mal que es claro. Interno.

Es interno y siempre es interno. Chau, no hay vuelta. Ojo, en las computadoras modernas, en las computadoras que creó Von Neumann, era externo, porque había un cable, una manguera, una boa que iba de la era CPU a la era memoria. Pero bueno, en las computadoras modernas es interno y nadie tiene duda. El bus PCI, ¿qué es? ¿Es? Externo. Sí, podría estar de acuerdo con eso. Pero si alguien hubiera dicho interno, ¿estaría mal?

Entramos en un terreno medio resbaloso, que es interno o externo a la placa principal donde está ese pilo de memoria. ¿Qué es? o al chasis que contiene la computadora, al gabinete. Entonces, habitualmente se lo reconoce como que es bus externo. ¿Por qué? Porque permite colocar tarjetas de expansión que son en principio externas, entre comillas, a la computadora principal o la computadora base, que es la que está en la placa principal. Pero, a ver, es una definición compleja por eso, porque en realidad, ¿externo o interno respecto a qué? Respecto a la placa principal, pero si dijéramos eso, hay computadoras que se implementan en múltiples placas, los multiprocesadores, ese tipo de cosas.

Es un terreno resbaloso, pero más o menos uno entiende... que un bus interno es aquel que se usa para interconectar cosas que nunca van a ser accesibles al usuario. Y ahí ya me van a salir con el banco de memoria que yo puedo cambiarlo. Entonces, también entramos en un terreno que es difícil. Entonces, lo que puedo decir es, bueno, vamos a ver, la intuición dice que El bus de memoria y los buses que conectan toda la circuitería que va por la placa principal es un bus interno. Mientras que los buses de los slots o el bus SATA que conecta discos o el SCASI,

## 00:50:56 – 00:55:54

vamos a ver que también conecta discos, son buses externos. Porque por más que el disco esté dentro del chasis, del gabinete, está fuera, digamos, de la placa base, de la placa madre del sistema. Bien. Bien. De los distintos tipos de buses, posiblemente los que más nos interesen como usuarios ahora de las computadoras, son los denominados... buses de expansión. Los buses de expansión son aquellos buses que se utilizan para conectar nuevos módulos a la computadora y ampliar sus capacidades nativas, las que vienen con el sistema base.

Los buses de expansión son muy importantes en la historia de los computadores personales. Los buses de expansión de alguna manera marcaron la historia de la industria de la computación porque son los que definieron el modelo industrial de la computadora personal. ¿Ustedes se acuerdan cuando en la primer clase vimos un poco el relato histórico de la computación, de cómo fue evolucionando? Y mencionamos qué compañía había sido la que revolucionó de alguna manera el mundo de la computación en ese momento.

Y había generado un nuevo paradigma. ¿De qué compañía estamos hablando? Apple. ¿Y qué máquina fue la que creó Apple? ¿Y cuál fue ese cambio paradigmático, cambio de paradigma? La arquitectura abierta. Exactamente. Creó una computadora con arquitectura abierta. Y una clave, una parte esencial de esa arquitectura abierta, ¿qué era? Era el slot de expansión. Era la ranura, ese conector que permitía que otras fábricas construyeran tarjetas que se insertaban en ese slot y le ampliaban la capacidad a la Apple II.

Eso creó ese modelo industrial, un modelo donde... Las computadoras y sus componentes, sus adicionales, sus expansiones, dejaron de ser fabricadas por el mismo fabricante, por uno solo y que te vendía todo. Y se arma una industria donde hay múltiples proveedores que trabajan para las mismas computadoras. O entonces, claramente, a partir de ahí, cambió. Y de hecho, IBM, como decíamos en aquel momento, muerde el anzuelo, preocupado por el crecimiento de Apple, y diseña su primer computador personal, el PC1, y acepta esa regla de juego.

Y en particular... le coloca un bus de expansión al primer PC, que con pequeñas modificaciones a partir del siguiente modelo, que es el siguiente PC con pequeñas modificaciones, se convirtió en el slot que todas las máquinas querían utilizar. Todos los que trabajaban para IBM querían usar para generar tarjetas de expansión y después de la copia, el clonado. Y

## 00:55:57 – 01:01:01

cuando ese bus, que era usado por las computadoras tipo XT, que era un bus muy simple, un bus que usaba básicamente... Prácticamente era el bus de memoria de la CPU con amplificadores, nada más. ¿Se acuerdan que yo les conté el primer procesador que usó IBM por una situación de que las memorias eran caras en ese momento y los tipos de chips que había? Además, eligió un bus de datos de 8 bits. El primer PC salió con 8088, no 8086. La diferencia es que el 8086... tenía bus de datos de 16 bits y el 8088 de 8. Adentro la CPU era de 16 bits ambas. Sus registros eran de 16 bits, eran igualitas.

Tanto el 8086 como el 8088. Pero el bus de datos, el que iba hacia la memoria en particular, en un caso de 16 bits y en otro caso de 8. Fue una estrategia de diseño bastante cuestionable a la distancia. eligieron usar el 8088. Entonces ese bus de expansión tenía bus de datos de 8 bits porque copiaba el bus de datos del XT. Cuando IBM diseña su computadora PC AT, AT creo que era Advanced Technology, cambia de microprocesador y deja de usar el 8088 y pasa a usar el 8286, que ese sí era full 16 bits en su bus de datos, pero a su vez tenía un bus de direcciones más amplio.

El 8086 tenía 20 bits de dirección, de bus de direcciones, con lo cual podía direccionar, ¿cuánto? Con 20 bits de dirección, ¿cuánto direcciono? Vamos a ver más fácil. Con 10 bits de dirección, ¿cuánto direcciono? 1,024. 1K. ¿No? Con 20 bits, 1K por 1K. Y eso es 1 mega. Entonces, el 8088 y el 8086, el PC original, el PC XT, Direccionaba un megabyte.

El 80286 cambió radicalmente y pasa a tener 24 bits de dirección y, por tanto, ¿cuánto direccionaba? Estamos lentos para la potencia de 2. No. No. No. Repitamos, 20 bits, 1 mega, 24 bits, 16 mega. Muy bien. Entonces, uno de los trucos que usó IBM en la especificación mecánica del bus de la computadora T, es que el slot estaba partido en dos.

Acá estoy viendo el slot de arriba, la tarjeta va así. ¿Por qué estaba partido en dos? Porque esta parte era igual que la parte de XT. Tenía 20 bits de dirección y 8 bits de datos. Y esta parte tenía lo que le faltaba, los otros 8 bits de datos y los 4 bits adicionales de dirección, más alguna señal de control adicional. ¿Por qué piensan ustedes que hizo esto? IBM. Exacto. Para que las tarjetas que estaban diseñadas para el bus del XT funcionaran en el AT. ¿Y por qué piensan ustedes que pensaron en eso? ¿Qué?

¿Qué? Exacto, por un tema estrictamente de estrategia comercial. Una computadora que sale al mercado para la cual no hay tarjetas de expansión, no hay demasiado interés, porque las tarjetas de expansión justamente lo que hacían era ampliar las capacidades de la máquina y adaptarlo a distintos funcionamientos, a

## 01:01:02 – 01:06:00

distintas necesidades. Yo saco al mercado una máquina que no tiene una tarjeta de expansión, Y entonces veo muy restringido la usabilidad, la aplicabilidad de esa máquina. En cambio, si salgo con una máquina nueva, pero que ya desde el día cero, cuando la pongo a la venta en las estanterías, tiene todo el conjunto de tarjetas disponibles que estaban para el modelo anterior, entonces no tengo ese problema. Claro, van a ser menos performantes, ¿no? ¿Por qué? Porque transfieren solamente 8 bits por vez, mientras que las tarjetas que usan todos los 16 bits de datos transfieren 16 bits por vez.

Bien. Este bus se convirtió en el bus más popular porque claramente al usar 16 bits, al usar 24 bits de dirección y todo lo demás, bueno, fue... A partir de ese momento lo cruzó todo el resto de industria, de industria que giraba alrededor de la aplicación de PC. Y entonces este bus se llamó ISA. ISA quiere decir Industry Standard Architecture. O Arquitectura Estándar de Industria. Un nombre muy pretencioso, ¿no? O sea, este es el estándar industrial para el mundo PC. Que, como dijimos, era un bus abierto, al igual que el bus XT, este seguía siendo un bus abierto.

La especificación estaba publicada. Características del bus ISA. Y bueno, básicamente, como dijimos, el bus... Además del conector mecánico que tenía, el resto de la especificación era el bus interno de la CPU con amplificador de señal para que no fuera muy cargada la CPU cuando yo colgaba tarjetas. Pero usaba el reloj de la CPU, usaba los bits de dirección de la CPU, usaba los bits de datos de la CPU, todo la CPU. A nivel de la clasificación, era un bus simple, muy simple.

Todas las transacciones que ocurrían en un bus ISA necesitaban, requerían de la participación del CPU. Era un bus maestro esclavo simple. ¿OK? A medida que avanzaron los PCs y se... comenzó a hablar de la posibilidad de pasar a 32 bits o de los nuevos procesadores que iban a pasar a 32 bits. También se vio la necesidad de empezar a mejorar de mejorar en particular la transferencia en esa búsqueda bastante baja. Empezaron a aparecer requerimientos más altos de discos, de controladores gráficos, una cantidad de cosas y entonces ahí ocurrió un fenómeno bastante interesante en la industria, que se acuerdan que yo les mencioné, que IBM intenta retomar el control de la industria y pasar de un modelo de arquitectura abierta a un modelo de arquitectura cerrada.

Es aquella ya famosa máquina PS2, que dijeron que era inclonable y a los dos días ya están todos chips copiados. Y esa máquina tenía un diseño adicional, también licenciable, o sea, patentado por IBM, que era el bus de expansión. El bus de expansión se llamaba MCA. por Micro Channel Architecture, arquitectura de micro canal. El micro canal era un bus inteligente de 32 bits con arbitraje... Yo me acuerdo que era centralizado. Bueno, no importa. Como bus inteligente tiene que tener arbitraje.

## 01:06:06 – 01:11:07

El lot claramente era distinto, totalmente distinto del bus ISA, o sea, no tenía nada que ver. Y lo que hacía IBM era, te licenciaba el uso del bus y tenías que pagarle al IBM no sé cuántos dólares por cada tarjeta que vendías. Los fabricantes de tarjetas, los fabricantes de PCs compatibles, toda esa gente, dijo, no, no, no, esto, pagarle a IBM, no, no hay locos. Nos juntamos y hacemos otro bus. Y ahí deciden hacer el bus EISA. El bus EISA, la E es de... Extended Enhancer, ISA, también es un bus inteligente de 32 bits.

Pero hicieron un truco que, en realidad, usar el mismo truco que había usado IBM al pasar de 8 bits a 16, para pasar de 16 a 32. Definieron un slot de forma tal que fuera compatible con las tarjetas ISA. Y fue realmente muy ingenioso. El slot uno lo miraba y era el mismo. O sea, tiene la misma forma que el slot ISA. pero visto de costado, las tarjetas tenían...

Si esto de acá, son los contactos había dos filas de contactos. Los contactos ISA y los contactos EISA. En realidad, los EISA son los que les falta la ISA para llevar a 32 bits. Entonces, yo venía con la tarjeta ISA, la insertaba. La tarjeta ISA termina acá. Entraba en contacto nada más que con los contactos correspondientes al ISA. Yo venía con una tarjeta EISA, tenía como un peine más grande. La insertaba y tocaba los ISA y los EISA.

¿Qué lograron con eso? Lograron el mismo efecto. Al día siguiente de la puesta en venta de las computadoras con bus EISA, había cientos de miles, millones de tarjetas disponibles en el mercado para esas máquinas. Cuando IBM largó el PC2, había algunas decenas de tarjetas máximo. También, bueno, sí, las tarjetas EISA insertadas en un bus EISA lo hacían trabajar mientras estuviera trabajando esa tarjeta, en forma simple, como un bus simple. Pero, a medida que se iba reemplazando por tarjetas EISA, a medida que iban saliendo al mercado, lograba que funcionaran esos slots en modo inteligente, con la máxima velocidad de transferencia.

Entonces, tenían un protocolo de comunicación más complejo, que hacía que cuando el pedido del bus lo hacían en tarjeta EISA, conmutaba a bus simple. La CPU tomaba el control, la hacía la transacción y después le devolvía el control al bus. Si el pedido del bus lo hacía una tarjeta EISA, se aplicaba el protocolo de arbitraje en caso que hubiera más de una y seguía trabajando en 32 bits y a máxima transferencia. Resultado, la industria... Ignoró IBM, se fueron todos por acá. IBM a los dos o tres años tuvo que retirar del mercado las PS2 porque era una línea de producción totalmente no rentable.

Y tuvo que construir máquinas con bus EISA. Que como no pagaba derechos, no tuvo problemas porque no había que pagarle nada a nadie. Era una especificación abierta igual que la EISA.

## 01:11:10 – 01:16:09

Bueno, algún otro ejemplo de bus para que... Pasó que siempre buscando aumentar la velocidad y mejorar, hubo varios intentos ahí... Uno de los principales problemas que había era el tema de los gráficos. Ya cuando empezaron a aparecer las máquinas de 32 bits, apareció la Macintosh y los países tuvieron que salir a competir con toda esa gráfica y todo eso. El problema de mover gráficos se convirtió en un problema pesado para los users. Había que transferir grandes volúmenes de información. Por ejemplo, imágenes. Entonces, eso...

Forzó un poco la búsqueda, el diseño de buses más veloces, por decirlo así. Y ahí apareció lo que llamamos el local bus, y apareció algún otro. Ustedes pueden leerlo en las notas. Pero que tuvieron una vida relativamente efímera, porque no hubo un consenso en la industria. Eran propuestas de un fabricante, que algún fabricante, por ejemplo, de tarjetas de video, que algún fabricante de tarjetas de madre, adoptaba, pues no todos, competencia, hasta que Intel decide que era hora de jubilar al bus EISA y mandarse, mandar un bus de mayor performance que lo llamó PSI.

El bus PCI, inicialmente un bus de 32 bits, inteligente, apareció ya por los principios de la década del 90 y se convirtió rápidamente en el estándar de facto. De hecho, las computadoras pasaban a tener varios buses, varios slots PCI, algún slot EISA, y progresivamente hasta el año 2000, más o menos, se fueron retirando al mercado las máquinas con EISA hasta que quedó el PCI, que tuvo varias versiones. Esto era la versión 1.0, la versión 2.0, que cambiaba básicamente la frecuencia de reloj. Después hubo una ampliación a 64 bits del bus. Y así estuvimos más o menos en la vuelta con varios sabores del PCI, hasta que hace unos años apareció una nueva...

un nuevo bus. Porque en realidad, por más que se llama igual, por más que se llama PCI Express... El PCI Express no tiene nada que ver con el PCI, pero nada que ver. En particular, el bus PCI original en todas sus versiones es un bus lo que se llama paralelo. Quiere decir que todos los bits, los 32 bits de la transacción, se transmiten en paralelo por líneas independientes. El PCI Express es un bus serial.

Los bits se transfieren, digamos, serialmente. Entonces, una tarjeta diseñada para un PCI Express no funciona ni a palos en un bus PCI y viceversa. En el medio, junto con el PCI, apareció el AGP, que básicamente, AGP creo que es Advanced Graphic Port o algo por el estilo, es un slot, es un slot de expansión diseñado específicamente para tarjetas de video. Con el PSI Express, Intel, intentó darle una velocidad de transferencia al PCI Express que pudiera servir tanto para funcionar como tarjeta de expansión de discos o de lo que sea, y también de gráficos.

Con lo cual, las computadoras de hoy prácticamente todas las que usan son solamente PCI Express. No hay

## 01:16:10 – 01:21:11

casi computadoras con AGP al día de hoy. Bueno. Después hubo otros buses en la historia, pero no interesa mucho. ¿Alguna pregunta? Bien, entonces... Vamos a ver ahora un poco cómo es que nosotros nos comunicamos con la entrada-salida. En la entrada-salida, en definitiva, en última instancia, van a estar los llamados periféricos.

Yo creo que ya hice este comentario. ¿Por qué se llaman periféricos a la impresora, al teclado, eventualmente al módem de interconexión con internet y cosas por el estilo? ¿Por qué se llaman periféricos? Exactamente, porque históricamente estaban en la periferia. En el medio del cuarto estaba la CPU y la memoria y en la periferia... En salas adjuntas o contiguas estaban las impresoras, las terminales, todas esas cosas. Entonces, en estos periféricos, en las computadoras, tenemos de distinto tipo. Tenemos básicamente lo que llamamos los transductores, que dijimos hoy.

¿Cuáles son los traductores? Son los que me permiten interactuar con la computadora. Por ejemplo, teclado. Por ejemplo, el monitor. Por ejemplo, el mouse, la impresora, el escáner. ¿Qué más? La tableta digitalizadora. El proyector.

O sea, todos los elementos que lo que hacen es esa conversión de señales eléctricas en algo que los humanos podamos manipular, podamos ver, escuchar, sentir. O al revés. Los traductores permiten que nosotros mediante acciones, típicamente acciones físicas, logremos que la computadora reciba la información que nosotros queremos que reciba. En principio la entrada-salida tiene ese objetivo básico. Sin embargo, históricamente se usó el mecanismo de entrada-salida, ya desde la época de Von Neumann, para otras funciones adicionales a la función de transducción, que no tienen estrictamente que ver con la interacción hombre-máquina.

Y se usaron para dos funciones adicionales, la función de almacenamiento y la función de comunicación. El almacenamiento me refiero a los discos. Al almacenamiento llamado masivo. O sea, ¿cuál es el problema? Normalmente la memoria que usamos, esta, la que está acá, es cara y es volátil. ¿En qué sentido es volátil? Yo le quito la energía a la computadora y esa memoria se borra. Entonces necesito memorias que... Sean baratas para poder tener mucha cantidad y memorias que sean no volátiles para poder mantener información a pesar de no tener energía eléctrica.

Bueno, entonces ahí aparecen todas las unidades de almacenamiento que conocemos. Por ejemplo, los discos rígidos o discos duros, los discos magnéticos en efectiva, por ejemplo, los CDs, los DVDs, los Blu-ray... Los pendrives, almacenamientos de tipo memoria flash.

## 01:21:18 – 01:26:20

Y también se usa la entrada-salida para los sistemas de comunicación. Y acá vamos a estar... Hablando no de interacción hombre-máquina, sino de interacción máquina-máquina. O sea, la forma en que yo comunico y transfiero información entre dos computadoras. Y eso se hace a través del subsistema de comunicación. Y también para el subsistema de comunicación se usa la entrada-salida para conectarlo al resto de computadoras. ¿OK?

Bien, pero entonces, yo para poder comunicarme con el teclado o con el monitor o con el disco duro o con el puerto serie o el puerto internet o lo que sea, ¿qué mecanismo voy a usar? ¿Cómo es el modelo de implementación de todos estos periféricos? Básicamente ese modelo pasa por los llamados controladores de entrada-salida. ¿Qué es un controlador de entrada-salida?

Bueno, es algo que le da la inteligencia al periférico para que funcione con el objetivo que está diseñado. El controlador de entrada-salida es el que permite que el teclado me mande el código de la tecla que yo apreté. O es el que hace que la impresora imprima la letra que yo le envié. O es el que permite que ocurra la grabación en las capas magnéticas que tiene la superficie del disco duro. O el que comanda la luz láser que graba el DVD. O es el que manipula las señales eléctricas que precisa para... hacer funcionar una comunicación mediante el protocolo Ethernet en una red local.

O sea, es la inteligencia el periférico. Ese es el controlador de entrada-salida. Es el que le da la inteligencia, es el que hace que funcione de esa manera. Entonces, en función... de dónde esté localizada esa inteligencia, de dónde esté localizado ese controlador de entrada-salida, se pueden ver distintas topologías o distintos escenarios, en particular referido a la inteligencia del periférico, ¿Está en el computador o está en el periférico? ¿Está en la caja de la computadora o está en la caja del periférico?

Depende, exacto. Y en función de ese depende, se pueden ver, se pueden visualizar los escenarios. El primero, el más sencillo, es así. Tengo la CPU, tengo la memoria, tengo el controlador de entrada-salida y tengo el periférico. Estos punteados representan los gabinetes que contienen la computadora y el gabinete que contiene el periférico. Entonces, en este caso, la inteligencia del periférico está dentro de la computadora.

Históricamente, estamos hablando de la prehistoria de computación en las primeras máquinas, las

## 01:26:20 – 01:30:29

de Von Neumann, digamos, este esquema era el que tenían las impresoras, por ejemplo. Lo que estaba en el cuarto contiguo eran los motores que movían el papel y los martillos electromagnéticos que disparaban las letras, los punzones para imprimir las hojas y pegar sobre las tintas. La inteligencia que hacía todo eso estaba en la CPU, estaba en una caja al lado de la CPU. O sea, la impresora tiene dos partes, la inteligencia por un lado y la impresora por otro. Por supuesto que ese diseño se dejó usar hace muchísimo tiempo. Sin embargo, hay un diseño actual de las computadoras actuales que responde a esto.

¿Cuál es ese diseño? ¿Qué periférico tiene esta característica en las computadoras actuales? El monitor, exacto. El monitor recibe señales donde básicamente le dicen qué punto prender y con qué color. Pero toda inteligencia que decide qué punto prender y de qué color está en el control de video. ¿Dónde está el control de video? está en un slot de expansión o en la placa madre, si está integrado, en la computadora.

El chasis, la caja del monitor, sí, hoy tienen, hasta tienen un microcontrolador, tienen un microprocesador, tienen cosas para elegir el contraste, el brillo, todas esas cosas. La relación de ajustar la pantalla para acá, para allá, los rombos, todo. Pero, Quien dibuja, quien genera la imagen, es el controlador de video. La inteligencia que muestra las imágenes está en el controlador de video que está dentro de la máquina. Bien. En realidad yo les dije que esto es lo actual.

Bueno, no les dije toda la verdad. ¿Por qué? ¿Por qué? ¿Por qué esto, que el controlador de video, en este caso, esté conectado directamente al bus interno, o casi al bus interno, ocurría en las máquinas con bus simple? Quiere decir, en las máquinas que fueron a la época del bus ISA. Hoy por hoy, el diseño, si es basado en PCI en particular, en PCI Express o en AGP, Aquí tiene otra cosa que normalmente se llama bridge o puente. Hay un puente entre el bus interno o bus de memoria y el bus externo o bus PCI o PCI Express o el que ustedes quieran.

Entonces, este es el bus de memoria, este es el PCI. Pero el control de dividida, en definitiva, responde a esta topología. Como ejemplo. Después tenemos... La variante... Siguiente

## 01:31:23 – 01:36:24

Esto que está acá es una interfase. En este caso... La inteligencia del periférico está en el periférico. Y lo que hay dentro de la CPU es algo que permite vincular el bus, en este caso el bus interno, o el bus ISA, con ese periférico a través de una conexión, porque claro, Esto está fuera de la CPU, está fuera de la computadora, hay que poner un cable o algo para poder conectar esto con esto. Los cables no son muy compatibles con un bus de alta velocidad, bus interno y demás, entonces hay que poner una interfaz.

Ejemplo típico de esta topología son las impresoras, las impresoras paralelo. ya están entrando un poco en desuso, porque todavía existen impresoras paralelo, en la vuelta, que utilizan una interfaz que es un protocolo de comunicación, en definitiva, un conector, es una especie de definición que incluye los conectores, incluye la parte eléctrica y de comunicación, que permite mandar la información que hay que imprimir al impresor. El famoso puerto paralelo. Eso es una interfaz. La interfaz en sí no tiene inteligencia.

Simplemente lo que hace es una especie de adaptación para que a través del bus yo pueda acceder a enviar la información al controlador, que es el que tiene inteligencia. ¿OK? Bien, el siguiente que vamos a ver es ya un poco más elaborado. Es así. Ah, por supuesto, acá yo puedo agregarle el bridge, o sea, lo que hice allá. También puede ser en este caso, o sea, siempre es la variante con bus inteligente siempre está. En este caso, tenemos múltiples periféricos, cada uno con su inteligencia.

En principio podrían ser del mismo tipo o eventualmente de tipo distinto. Y la conexión, dado que recorre a todos, es una conexión de tipo bus. Esto es un bus. Una interfaz conecta dos entidades entre sí. Si yo tengo más de dos entidades, siempre tengo que usar un bus. Y entonces, dado que aquí afuera tengo un bus y aquí adentro tengo otro bus, voy a precisar qué. Voy a precisar un adaptador de bus.

## 01:36:24 – 01:41:26

Algo que adapte la parte mecánica, la parte eléctrica y el protocolo de comunicación de este bus con todas esas características de este bus, que son otras. ¿Alguien conoce ejemplos de esta topología? Sí. Sí. Repetimos hasta que te escuche bien. Sí. Bien. Sí. OK. ¿Y qué me estás queriendo decir con eso?

Correcto. Entonces, ¿esto qué podría ser? Este bus. ¿Alguien sabe qué quiere decir USB? Esto, por ejemplo, es el UCB. ¿No? El UCB es un bus. El tema es que la forma de implementación usa hubs por un tema eléctrico. No importa, pero es un bus porque todos pasan por el mismo lugar, con lo cual solamente uno puede estar transfiriendo. ¿No?

Y como efectivamente, comenta el compañero, yo en realidad, si bien a mí me parecen como muchos puertos en el PC, o compro un hub USB y lo enchufo en un puerto del PC y lo convierto en cuatro, o más, lo que sea. En definitiva, lo que estoy haciendo es al único, o a veces tienen dos, al controlador USB o al adaptador USB que tiene definida la computadora, le conecto múltiples dispositivos. Que en el caso de USB, típicamente son distintos. Allí conecto un teclado, conecto un mouse, puedo conectar un pendrive, puedo conectar un disco duro, puedo conectar una impresora. O sea, hay muchas cosas que puedo conectar a un bus USB. Bien, otro ejemplo más de esto. No.

No. Las tarjetas de red son más parecido a esto. No, porque la tarjeta de red tiene el controlador adentro del PC. Lo que sale básicamente es el caletamento. Sí. Pero es un bus de red, es otra cosa. Estamos hablando de una red de comunicación y no de un bus de periféricos. Por supuesto que con las interfaces de 10 gigabits Ethernet ya se entra a confundir qué es un bus externo y un bus interno y eso podría ser considerado como un bus de interconexión.

Pero bueno, estamos en un terreno ya más resbaloso. Otro ejemplo. Hay dos ejemplos más que hay en el mundo de los discos. Ese justo es una excepción media rara. ¿Estás hablando de cuál vos? Estás hablando de lata. ¿Estás hablando de lata? Bien. Bueno, a ese vamos a explicarlo en un ratito. Sí, es parecido a esto. Tenés razón. Pero se parece más al último que vamos a ver.

Hay dos más que cumplen esto. Uno se les casi... Small Computer System Interface. Una interfaz, un bus muy usado en discos hasta hace un tiempo. Hoy por hoy, en realidad, se usaba el SCSI cuando uno quería discos de alta performance o cuando uno quería construir RAIDs. O sea, ¿alguien sabe lo que es un RAID de discos? Sí, bueno, en realidad es un arreglo, de discos redundantes. Donde básicamente el raíz más simple es el espejo.

Tenés un disco espejado del otro. Y arreglo más complejo tenés N más 1. O sea, hay cuatro discos y hay un quinto que de una forma permite reconstruir

## 01:41:26 – 01:46:26

cualquiera que se rompa. Hasta hace un tiempo, la forma de hacer raíz y la forma... y la forma de tener alta performance en los discos se usa escasez. Hoy por hoy hay otra alternativa. ¿Cuál es? No compran máquinas ustedes últimamente, no están en el mercado. Hoy lo dijeron. Exacto, exacto. El Serialata, que eso significa SATA, es un bus especializado en discos. Pero permite hacer esas cosas. Entonces, si bien uno, por una cierta deformación del lenguaje, habla de controlador SATA o de controlador SCSI, para este alminículo que va acá, Estrictamente hablando, si estamos hablando de discos usados en forma independiente, o sea, discos simples, puestos muchos, ya sea en SATA o sea en SCSI, estamos hablando de un adaptador.

¿Por qué? Porque no tiene mucha inteligencia. No tiene inteligencia vinculada a los discos. Tiene inteligencia vinculada a convertir de un bus a otro bus. Nada más. Pero cuando hablamos de raíz, cuando hablamos de armar arreglos de discos redundantes, ahí esto se convierte en un controlador. ¿Por qué? Porque la inteligencia del armado del arreglo está en ese lugar.

La inteligencia de cómo grabo en el disco, de cómo muevo las cabezas, cómo hago todo el sistema ese, está en el disco. Y si solamente me dedico a eso, a que el disco grabe y lea, entonces con un adaptador de bus simplemente transfiero del bus PCI al bus PCI. SATA y llego al disco, ya sea para escribir en el disco o para leer. Pero si yo quiero que haya espejo o yo quiero que haya ese N más 1 de redundancia y no quiero hacerlo por software, o sea que quiero que sea transparente para el programador, yo mando a escribir en el disco y se escribe automáticamente en los dos. y si uno falla me lee de uno y si todo demás que significa un arreglo de discos redundantes, esa inteligencia se pone en este lugar.

Entonces, el controlador del arreglo está acá y la inteligencia del arreglo está acá y la inteligencia de los discos está ahí. Hay como una distribución de la función. aunque con un cierto grado de especialización. La inteligencia del arreglo es la que está dentro del PC, en el controlador. La inteligencia de la lectura del disco es la que está en el disco. ¿OK? Vayamos ahora al ejemplo de lata. El cable es el chato grande que dijo el compañero. Bien, eso se parece más a esto. Porque en realidad hay que ir a la historia del ATA o del IDE para entender cómo se llegó a lo que vamos a explicar.

Los discos originales, o sea, los primeros discos, los discos de PCXT, de PCAT, los discos de las máquinas viejas, respondían a este esquema. ¿No? La inteligencia del disco estaba en el controlador de entrada, sería el controlador de discos. La tarjeta que iba en el PC era la que tenía inteligencia. ¿Qué había acá?

## 01:46:26 – 01:51:26

Había un motor para hacer girar el plato, había un motor, un motor llamado motor lineal para mover las cabezas y amplificadores de las cabezas de grabación y de lectura. Y había cables, eran dos cables, un cable un poquito más fino, un cable finito y un poquito más grueso, eran dos cables por cada disco que iban acá. El controlador típicamente tenía dos puertos, manejaba hasta dos discos. Entonces había dos juegos de cables, uno de ellos era el mismo que iba a los dos discos y después había uno individual, el finito, iba uno a cada disco. ¿Qué viajaban esos cables?

Viajaban las órdenes al motor para que se moviera, el que girara, las órdenes al motor para que desplazara las cabezas y por los cables finitos viajaba las señales eléctricas de las cabezas, tanto la que grababa como la que leía. Ese modelo luego evolucionó cuando alguien dijo, ¿por qué no ponemos... Toda esa inteligencia, la que hace mover las cabezas, la que define dónde está la información, cuánto tengo que mover, qué motor tengo que accionar, bla, bla, bla, la he movido en el disco. Y ahí crearon el IDE o ATA. Que en realidad lo que precisa ahora es más parecido a esto, a un adaptador.

que lo que tiene que hacer básicamente es comunicar el bus que uses, ya sea PCI o ISA o bus interno, lo que sea, comunicarlo con el bus IDE, con la inteligencia que está en el disco. Pero este adaptador lo hicieron respetando el tema de cuántos discos puedo poner. Entonces, le generaron dos puertos también y a cada uno de esos puedo conectar dos discos. porque siguen manteniendo parte de la especificación original de los discos originales de PC. El serialata rompe con eso, no tiene nada que ver, es un bus serial, totalmente distinto, y entonces sí vaya a un esquema de este tipo, con eventualmente inteligencia para hacer el raíz. ¿Preguntas?

¿Se entendió esto? ¿Sí? Bueno. Bueno, ya vimos cómo más o menos se conectan las cosas, dónde puede estar la inteligencia. Y lo que nos falta ver para terminar es, en definitiva, cómo me comunico con esa inteligencia. Cómo yo, programador, hago que el programa interactúe con la impresora, con el teclado, con el disco. O sea, vamos a ver la comunicación.

con el controlador de entrada-salida. Hay dos formas básicas de hacer la comunicación con el controlador de entrada-salida. Por ahora, vamos a ver. Hay un detalle que es importante mencionarlo, pero después en realidad para nosotros va a ser transparente. Si la transacción va a ocurrir sobre un bus PCI o un bus inteligente, antes que ocurra la transacción tengo que hacer algo sobre el bus. Antes de hablar directamente con el control de salida voy a tener que indicar al bus que voy a hacer la transacción. Vamos a obviar esa parte.

Vamos a suponer que no existe, simplemente me va a preocupar en este caso de cómo hablo con el control de entrada y salida. Cómo hablo con el bus va a ser muy parecido a cómo hablo con el control de entrada y salida. Y hay dos formas de hablar con el control de entrada y salida. A través de memoria compartida, o sea, a través de direcciones de memoria que son vistas como memoria para la CPU, como si fuera en memoria.

## 01:51:28 – 01:56:32

O a través de registros. ¿Qué son los registros de entrada-salida? Los registros de entrada-salida son posiciones de memoria, o sea, son memorias de tipo registro que están en los controladores de entrada-salida. Y a los cuales yo accedo mediante una de las dos formas que vimos en su momento cuando estuvimos describiendo cómo se caracterizaban las arquitecturas von Neumann. ¿Se acuerdan cuál eran esas dos formas? Una era entrada-salida con espacio de direcciones compartido con la memoria o entrada-salida con espacio de direcciones propios.

¿Se acuerdan que cuando usábamos, o cuando la arquitectura definía parte de su diseño, que iba a usar un espacio de direcciones compartido, acceder a la entrada-salida, dijimos, se hacía con las mismas instrucciones que accedíamos a memoria. Mientras que si usábamos un espacio de direcciones propio para la entrada-salida, el acceso a la entrada-salida se hacía a través de instrucciones específicas. ¿Cuáles? Las mencionamos, son dos. Una para leer y otra para escribir. No. Se llama entrada-salida. ¿Cómo se llaman las instrucciones?

In y out. Ahora bien. Acá se puede generar un poco de confusión. Yo estoy hablando de registros de entrada-salida. Estos registros, este es el controlador, los registros están acá. Es un banco de registros como el de la CPU, como el que tiene la CPU, solo que está en el controlador de entrada-salida. Para acceder a estos registros es que tengo las dos variantes arquitectónicas en la CPU. Tengo arquitecturas de espacio de direcciones compartido y tengo de espacio de direcciones Esto tiene que ver con cómo veo yo o cómo accedo desde la CPU a estos registros.

Después dijimos que hay otra forma de comunicación con el control de entrada y salida, que es memoria compartida. ¿Qué es la memoria compartida? Es una generalización de esto. O sea, en vez de tener un conjunto limitado de posiciones, tengo memoria. Tengo 2 giga de memoria en la tarjeta de video. Entonces, para este caso, solo se usa espacio de direcciones compartidas. Y no es por una razón teórica.

Acá no estamos haciendo teoría. Estamos hablando de presentaciones prácticas. ¿No? La implementación práctica que tiene espacio y direcciones propio para entrada y salida es la 8086, la familia, o si quieren, arquitectura X86. A pesar de tener un espacio de memoria propio para entrada y salida, cuando se implementa la arquitectura PC, la parte de video se hace por memoria compartida. Al video se accede usando instrucciones iguales que la de un móvil.

## 01:56:33 – 02:01:35

¿Por qué es eso? Bueno, porque una razón histórica del diseño de Intel hizo que el espacio de decisiones propio de entrada a salida fuera 64K. Y 64K obviamente no da para nada para los controladores móviles. de video que aparecieron ya mismo en las primeras épocas de los PCs. Ese es el problema por el cual pasamos a la media compartida. Pero bueno, de estos dos casos, cuando es media compartida, es media compartida, no tiene mucho misterio, o sea, no la puedo escribir, la puedo leer, no hay demasiado misterio. Pero los registros de entrada-salida tienen comportamientos un tanto extraños que conviene detallar.

Hay de solo escritura. Hay de solo lectura. Hay de lectura... Escritura independiente. Por realidad, llamémosle solapados. Vamos a escribirlo bien, así queda más claro. Solo lectura y solo escritura solapados. Hay de lectura-escritura y hay estructuras de stack de registros.

Bien. ¿Qué es un registro de solo escritura? Es un registro que solo puedo escribirlo. Estoy atravesando. Un registro de solo escritura, solo puedo escribirlo. Si lo leo, me da cualquier cosa. No sé qué me da. ¿Qué me devuelve? Un registro de solo lectura, solo puedo leerlo. Si lo escribo, no altero su valor. Un registro de solo escritura, solo lectura... o solo lectura, solo escritura, solapados, es una cosa bastante extraña.

Lo puedo leer y me da un valor, lo puedo escribir, pero lo que yo leo no es el valor que yo escribí. Son dos registros, uno de solo lectura y uno de solo escritura, que están en la misma dirección. Notemos que esto es un mecanismo de comunicación con el control de entrada y salida. Esto no es memoria. Parecen memoria, no son memoria. Los de lectura y escritura son los más normales, por decirlo así. Yo escribo y leo lo que escribí. ¿No?

En principio. Y el estado de registro es una cosa bastante extravagante, que es... Cada vez que yo leo una dicción, la dicción que de entrada a salida donde está el registro, lo que hace es que la próxima vez que yo lea el registro sea otro. La próxima vez que yo lea es otro, la próxima vez que yo lea es otro, es otro y así cíclicamente. Lo mismo pasa con la escritura. Ustedes preguntarán, ¿a qué retorcido mental se ocurrió todo esto, no? Bueno, una cosa, vale aclarar que no es a los docentes de arquitectura que pensemos maldades para poner los exámenes.

No, estos son diseños reales. ¿Qué pasa? En una época, como he dicho, el diseño original Intel, dijimos, tenía pocos bits de dirección. Había poco espacio. Con lo cual, también para ahorrarnos unas patitas en algunos lugares y otras cositas, Los diseñadores dijeron, bueno, vamos a ahorrar, vamos a poner demasiadas direcciones de los registros. Y entonces empezaron a aparecer los stacks de registros, una cosa bastante extravagante, consecuencia de no querer usar muchas direcciones de entrada y salida para el mismo controlador.

¿Por qué solo escritura y por qué solo lectura?

## 02:01:35 – 02:06:38

Bueno, porque en realidad... No lo pienses como memoria, piénselo como una vía de comunicación con el controlador. Por ejemplo, si yo quiero mandar un comando al controlador para que haga algo, ¿para qué quiero leerlo? Si yo sé lo que escribí, yo quiero mandarle un comando. Esto no quiero guardar el comando, quiero que lo ejecute. Entonces, en realidad, volver a leerlo no me importa. De ahí salen los de solo lectura. Si el controlador, que es un controlador de comunicaciones, o el teclado, el teclado me quiere decir la tecla que leyó.

¿Para qué quiero escribir encima de la tecla? ¿Para qué querría escribir encima de la tecla que me informa el teclado? Entonces ese registro es el estado de lectura. Solo tiene sentido leer la tecla. Si yo escribo en el teclado, la tecla no se va a bajar sola. Eso no funciona así. Entonces, de ahí surgen los de solo lectura. Lo de solo lectura y solo escritura solapados es justamente para ahorrar direcciones. Es cuando tengo necesidad de usar tanto escritura para mandar comandos como lectura para recibir datos, pero no quiero gastar demasiadas direcciones. Entonces, además de los bits de dirección, uso el rewrite para seleccionar el registro respondido.

Cuando escribo, selecciono un registro. Cuando le digo, selecciono otro. ¿OK? Si bien no es obligatorio, es común que los control de entrada y salida, especialmente los que tienen que ver con las comunicaciones, los que tienen que ver con los teclados o los algunos otros dispositivos de ese tipo, las impresoras, tienen algunos registros cuyas funciones son características. Hay un registro de estado siempre, o casi siempre. Un registro de estado que es un registro por el cual el controlador del periférico me informa el estado del periférico.

Me dice, por ejemplo... La impresora no tiene papel. La impresora está en línea. La impresora se atascó. La impresora está disponible. Este registro típicamente es de solo lectura. Solo puedo leer porque me está informando del estado del periférico. Habitualmente hay un registro que es un registro de control. Ojo, los nombres no tienen por qué ser exactamente estos. Lo que estamos describiendo son las funciones, las funcionalidades de los respectivos registros.

En los registros de control, lo que hacen es permitirle al programa que controle características del funcionamiento del periférico. Por ejemplo... Si estoy controlando, no sé, a ver, una comunicación serial. le controlo qué velocidad va a tener esa comunicación, cuántos bits voy a traficar cada vez, cosas por el estilo. Si estoy controlando un disco duro, le mando un comando que sea escribir o un comando que sea formatear el disco, un comando que sea lo que sea. Y después tenemos el o los registros de datos.

Este puede ser uno solo, que puede ser de solo lectura, de solo escritura, en caso que sean periféricos unidireccionales. En el teclado, como dijimos recién, soy a poder leer teclas. En la impresora, típicamente, solamente voy a mandar caracteres a imprimir. O puede ser lectura y escritura. Hay periféricos que son bidireccionales. Por ejemplo, un puerto de comunicación es Ethernet, una interfaz Ethernet. Y esos registros de datos pueden ser, a su vez, separados. Pueden ser datos de entrada, datos de salida.

Están separados. Por ejemplo, el de salida solamente es escritura, datos de entrada solamente es lectura. Entonces, no es obligatorio que estén estos, pero ustedes van a poder identificar, si miran la hoja de especificación de un control de entrada y

## 02:06:38 – 02:07:22

salida típico, van a encontrar estas funciones disponibles. O sea, un registro en el cual más o menos puede saber cómo está el estado del periférico, uno o más, porque capaz que son muchos registros. Si el periférico es muy complejo, capaz que no me alcanza con un solo registro para saber su estado. Necesito tener varios registros. Lo mismo con el registro de control. Si capaz que el periférico es complejo, Tengo que programarle muchas cosas para que se comporte de la manera que yo quiero. En ese caso tendré más de un registro de control. Y bueno, con los registros de datos que dijimos recién.

Pueden ser bidireccionales o unidireccionales. ¿OK? Preguntas. Si no hay preguntas, buen fin de semana. Nos vemos el lunes.
