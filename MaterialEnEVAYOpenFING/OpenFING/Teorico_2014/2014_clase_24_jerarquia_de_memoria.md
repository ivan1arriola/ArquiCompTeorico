---
id: "T09_2014_clase_24_jerarquia_de_memoria"
curso: "Arquitectura de Computadoras"
categoria: "por_tema"
tema_codigo: "T09"
tema: "Rendimiento, pipeline, superescalares y jerarquía de memoria"
tipo: "teorico_2014"
anio: 2014
numero: 24
titulo: "Clase 2014 #24: Jerarquía de memoria"
duracion: "02:16:00"
fragmentos: 27
subtitulos: 1823
palabras: 12991
fuente_vtt: "OpenFING/Teorico_2014/vtt_originales/2014_clase_24_jerarquia_de_memoria.vtt"
archivo_jsonl: "OpenFING/Teorico_2014/2014_clase_24_jerarquia_de_memoria_fragmentos.jsonl"
---

# Clase 2014 #24: Jerarquía de memoria (2014)

- **Tema:** T09 — Rendimiento, pipeline, superescalares y jerarquía de memoria
- **Tipo:** Clase teórica (2014) | **Año:** 2014 | **Duración:** `02:16:00` | **Fragmentos:** 27 | **Palabras:** 12991
- **VTT original:** `OpenFING/Teorico_2014/vtt_originales/2014_clase_24_jerarquia_de_memoria.vtt` | **JSONL RAG:** `OpenFING/Teorico_2014/2014_clase_24_jerarquia_de_memoria_fragmentos.jsonl`

> **Nota para agentes de IA:** Transcripción automática depurada en párrafos sin invención ni corrección académica del texto hablado. Contrastar términos técnicos contra `02_Apuntes_Teoricos/` y citar `id` + marca temporal.

## Índice de bloques (5 min)

| Bloque | Rango | Palabras | Inicio texto |
|---:|---|---:|---|
| `p001` | `00:00:00 – 00:05:03` | 448 | La última clase de teórico que toca temas que van para la evaluación tanto ... |
| `p002` | `00:05:03 – 00:10:06` | 577 | nacimiento de cargas por el sistema. Por lo cual, A nivel de densidad, o se... |
| `p003` | `00:10:06 – 00:15:05` | 484 | Son, en definitiva, una decisión en ingeniería. La decisión en ingeniería b... |
| `p004` | `00:15:07 – 00:20:09` | 437 | La memoria, cuanto más grande, más cara y más grande, más barata y más lent... |
| `p005` | `00:20:16 – 00:25:17` | 524 | Esta afirmación, dicha en principio como característica del principio, part... |
| `p006` | `00:25:17 – 00:30:18` | 521 | de ventanas, se tendrá que notar que las plataformas de la máquina se desga... |
| `p007` | `00:30:19 – 00:35:20` | 408 | del rendimiento de la computadora, es decir, qué tan rápido ejecuta el prog... |
| `p008` | `00:35:24 – 00:40:25` | 570 | Esta forma me dice que el tiempo promedio, o sea el que va a ser efectivo, ... |
| `p009` | `00:40:25 – 00:45:25` | 551 | en el siguiente loop. ¿Qué va a pasar con el programa? ¿Qué es lo que va a ... |
| `p010` | `00:45:26 – 00:50:29` | 591 | programas de test que intentan reflejar en su promedio lo que puede ser la ... |
| `p011` | `00:50:31 – 00:55:31` | 435 | y en ese caso, la densidad del reloj que mencionó hoy, sí determina el clim... |
| `p012` | `00:55:31 – 01:00:38` | 501 | tiempos, el transferencia más el ciclo. ¿Cómo lo hacen? Mediante el sistema... |
| `p013` | `01:00:38 – 01:05:40` | 443 | al tema de la memoria callejera. Como dijimos al principio, la memoria cach... |
| `p014` | `01:05:41 – 01:10:43` | 494 | entre caché, fuera de caché, etc. Entonces, en realidad, cuando vos vas a l... |
| `p015` | `01:10:43 – 01:15:45` | 531 | Entonces, un tema que claramente influye, que es el de la mano, en este mom... |
| `p016` | `01:15:45 – 01:20:45` | 456 | Es el conjunto, lo que se llama esa línea de Cayenne. Esos cuatro elementos... |
| `p017` | `01:20:47 – 01:25:46` | 285 | de 64.000 bytes Entonces, tengo el número principal que son en total 10 meg... |
| `p018` | `01:25:51 – 01:30:51` | 332 | hacer 16 por 2 a la 20 Dividido 64 por 2 a la 10 Esto es 16 sobre 64 por 2 ... |
| `p019` | `01:30:53 – 01:35:52` | 469 | Entonces, fíjense cómo funciona esto. Bueno, si llegan a verlo, ¿cómo va a ... |
| `p020` | `01:35:54 – 01:40:56` | 486 | cuántos bytes o cuántas líneas de 4 bytes tengo desde el comienzo del bloqu... |
| `p021` | `01:40:56 – 01:45:57` | 560 | Con los 8 bits más indicativos voy a tener lo que sería el tag para saber s... |
| `p022` | `01:45:58 – 01:51:02` | 342 | Pero claro, en función del tamaño de la calle y en función del tamaño de la... |
| `p023` | `01:51:02 – 01:56:00` | 437 | esto? Es como poner un comparador a la salida de una memoria, y si vos tené... |
| `p024` | `01:56:02 – 02:01:03` | 444 | chaco. Vos dijiste que si el problema es una red muy grande, que la carga. ... |
| `p025` | `02:01:10 – 02:06:13` | 553 | en esta I o puede estar en esta I O sea, ahora para cada elemento, cada blo... |
| `p026` | `02:06:13 – 02:11:16` | 543 | usa más o menos esto. En nivel 2 y en el nivel 3 se usa N vías asociativas,... |
| `p027` | `02:11:16 – 02:16:00` | 569 | Y yo lo estoy dando, lo estoy leyendo en mi caché, hit, hit, hit, hit, hit.... |

---
## 00:00:00 – 00:05:03

La última clase de teórico que toca temas que van para la evaluación tanto presencial como a modo de examen. El último tema es la teoría de memoria, que es lo que debemos estudiar en la teoría. No es la última clase que vamos a tener, pero en principio tendríamos una o dos clases más, en función de cómo sea la asistencia, en la cual vamos a hacer consultas, les digo después que hay preguntas, preguntas, preguntas, y algún ejercicio, como ejemplo, o un examen, por ejemplo. Esa sería la clase del Liga Ernest y el Riego y la clase del Liga Blueness.

El Liga Ernest tendríamos un cambio de salón. El viernes es mañana de muestra, y entonces asignaron, se han ocupado con la muestra, han asignado el C-22. Entonces, la idea es hoy terminar todo el tema de hoy, todo el curso, día de diciembre es repaso. Gracias. La otra pequeña federación administrativa o ser administrativa es las notas que están publicadas en el tema de la guía de molestia en un aeropuerto, que son las figuras, no es la mano, la verdad es que es la mano, que se va de cuenta otra vez que...

estudien por distintos temas que vienen a escaso en este último tiempo de modificar Pero estamos aquí a decir que en algo más adelante, por si quiera, vamos a avisar. Pero en definitiva, lo que está mal es una lámina, es una figura que muestra algo que no mejora. Dicho esto, ¿hay una duda, una pregunta? No. Pues arrancamos con el tema del día de hoy, que en definitiva es... QUEDARQUÍA DE MEMORIA. ¿Qué es el tema de la QUEDARQUÍA DE MEMORIA?

Tiene que ver con aspectos que nosotros hemos hablado ya en el curso, Cuando vimos, por ejemplo, cómo se construía la memoria. Ustedes recuerdan que hay distintas técnicas de fabricación de memoria, y esas distintas técnicas de fabricación tienen ventajas y desventajas. Ustedes se acuerdan que hablamos, creo que lo habían buscado, ¿no? Hablamos de memorias sintáticas, dinámicas, reservadas, etc. una serie de variantes de construcción, de memoria, que básicamente, ¿qué podemos decir de las dos características principales entre las nubes llamadas estáticas y las familias de nubes reales de San Sincrono y Calderón?

¿Qué podemos decir de esos dos características como contrapuestas? Es que en las dinámicas se puede, por lo largo que hay, volver a vivir. ¿Por qué hay dinámicas? Porque nosotros somos inmóviles, ¿no? No, porque es una razón. La razón es la razón. Pero hay diferencias entre tácticas y dinámicas. ¿Se acuerdan que en la táctica se encontró con flip-flops? ¿No? Mientras que en las dinámicas se usaba una propiedad electrónica que era el

## 00:05:03 – 00:10:06

nacimiento de cargas por el sistema. Por lo cual, A nivel de densidad, o sea cantidad de megabits disponibles en un circuito, en un chip, cuál es la mejor, cuál es la más adaptada. La dinámica, porque si es un transistor, tenés un bit. Mientras que la estática, pensábamos que era menos de 0,6 a 0,9 para todo el mundo. No, porque no es tan mal el ciclón. O sea, era más normal, vinculado, etc. Con lo cual, las memorias dinámicas tienen una mejor relación precio por bit, precio por megabit, o por gigabit, o por centímetro. Son más baratas.

porque a una misma cantidad de transistores, en definitiva, lo que se fabrica son transistores en un chip, una memoria tiene el orden 6 veces más capacidad que la otra, con lo cual, potencialmente, es un derecho gratuito. Y con razón de que me descargue en cantidad de razones, es muchísimo gratuito. La razón es mínima, que es ella misma, como una realidad en general. ¿Cómo es como una partida? ¿Qué pasa con las memorias dinámicas respecto a las gráficas? Son más lentas, un problema de velocidad.

Entonces, esto que estudiamos o que vimos en su momento para las memorias electrónicas, También se da en relación a otro tipo de memoria, que son las computadoras. ¿De qué me voy a pensar que estoy hablando? ¿Quiere otra cosa que recuerda una computadora de tres horas más? ¿Lo dijo? ¿No? Los discos almacenan información, ya sean discos de formato flash RAM o los discos magnéticos. ¿Y por qué se usan discos magnéticos o discos de tipo flash? Nuevamente, por un tema de costos.

El costo por bit o el costo por megabit de un disco duro es mucho menor que el costo de una memoria final, que a su vez es mucho menor que el costo de un stack. ¿Y cuál es el precio a pagar? El precio a pagar es el tiempo que demora en acceder a la información. ¿Se acuerdan que en el caso de un disco, de lo que habíamos hablado, por involucrar elementos mecánicos, ¿de qué orden de magnitud estamos hablando que demora para acceder a un cálculo? ¿10 milisegundos? 10 milisegundos. Estamos hablando de 10 milisegundos. Mientras que en el humor estamos hablando de los órdenes de milisegundos o nanosegundos.

O sea, estamos hablando de órdenes de magnitud distintas. también tiene otros dispositivos distintos. Con lo cual, digamos, por supuesto, esto cambia con el tiempo y cambia a medida que la tecnología avanza. Hoy es muy común tener memorias principales en la computadora que antes eran discos, ¿no? Pero ahora los discos también son más grandes, o sea, ahora hay un disco estándar en kilobytes. Cuando hace, no sé, con el principio de la década de 80, el tipo de náufrago era de 5 MHz. Estamos hablando de que hay una diferencia que no son las magnitudes negras. Es eso la magnitud.

Entonces, ¿qué es lo que sucede? Hay una regla práctica, que es una regla que tiene que ver con la cuestión económica, que tiene que ver definitivamente con la cuestión de utilidad. ¿Dónde? A medida que aumenta la velocidad de acceso a una memoria, aumenta su costo. Si yo quedo en las máquinas, tengo que pagar más. y al principio me ocupas más espacio. Esto podría ser difícil. Pero si no, te vas a pagar más. Entonces, las computadoras se diseñan para lograr un balance apropiado entre el costo y el desempeño.

## 00:10:06 – 00:15:05

Son, en definitiva, una decisión en ingeniería. La decisión en ingeniería balancea el rendimiento con el costo. Si yo quiero hacer una supercomputadora que toda su memoria funcione a la misma frecuencia de reloj de trabajo del CPU, va a costar decenas de miles de dólares o capaz que hasta cientos de miles de dólares. En cambio, si yo uso un disco magnético de un terabyte, capaz que la computadora me cuesta menos de mil dólares. Entonces, la pregunta es, el mercado, el comprador, ¿está dispuesto a pagar los cientos de contabilidad que va a comprar? Y bueno, depende.

Capaz que, no sé, la NASA está dispuesta a pagar eso y mucho más una sola computadora que tenga todo su capacidad de almacenamiento hecha y pueda adaptarla. Deja, de abajo, de moda. porque lo precisa para el tipo de prestación. Ahora, para nuestra casa, si la comprás a la tocadora, la comprás a la funcionaria, te lo hacen difícil y te lo compra bien. Entonces hay una decisión de ingeniería que hace un balance entre precio y rendimiento. Entonces me cuesta construir la máquina y el rendimiento todo.

Y entonces así surge una jerarquía de memoria que podremos decir que en el tope más arriba de la jerarquía Están los registros de la CTU. Se acuerda que los registros de la CTU, en iniciativa, tienen como origen, en la directiva conigna, esta misma iniciativa, esta misma presión, como se dice. Se acuerda que Los registros son memorias rápidas, muy rápidas, que trabajan a la misma frecuencia que las pruebas. Y por eso están atentos. Y se diferenciaba la limpiada del protocolo MIMA de la limpiada principal, que era enfrentada con otras tecnologías mucho más baratas, pero también funcionaban bien.

Luego, Vamos a estudiar, el día de hoy, que actualmente existen, por lo menos, otros dos pasos en la jerarquía delta que estamos hablando. Hasta llegar acá, a lo que podemos llamar como la memoria principal. Esto, hasta acá, es la que nos llamamos, hasta ahora, memoria en el punto volumen. De los múltiplos, acá está el número. Hoy por hoy, la mayoría de los diseños de computadoras tienen al menos dos más, aunque la tendencia actual es cerrar tres. Que se llaman calle. Memoria, calle, número uno.

Memoria, calle, número dos. Hasta hace un poquito tiempo, tenemos aquí la cosa de la generación anterior, y el caché, la generación de caché, que se llama L1, L1, L1, está a tiempo de ese tributo también, mientras que la generación de caché de L2 trabajó de acero. Los procesos actuales, podríamos afirmar que la mayoría, no todos, tienen un tercer nivel de memoria caché. Los dos primeros, el CPU y el CPU, aunque no tienen la misma velocidad que el CPU, no son 100% de velocidad completa, y tienen por fuera otra memoria caché, ¿Qué son los niveles?

Esta aplicación de esta misma idea de, bueno,

## 00:15:07 – 00:20:09

La memoria, cuanto más grande, más cara y más grande, más barata y más lenta. Por aquí abajo tendríamos los ricos. Hoy podríamos... Tiene que pensar en una intermedia que sea el artículo 2, playa. Ahí podríamos hacer una fracción intermedia de la memoria principal del artículo 2. Esa es mi idea que veníamos hablando. Las memorias rápidas son caras, por lo tanto no puedo poner muchas. se repite en el diseño creando memorias intermedias entre la memoria principal, la autodidámica y una memoria caché entre la memoria principal y la dinámica, los registros que son de memoria estática agregando distintos niveles de memoria estática también o dinámica muy rápida o más rápida que vaya generando esta jerarquía de memoria donde aquí tengo la CPU, acá arriba tengo la CPU y a medida que yo bajo la jerarquía pago el precio de las plataformas, pago el precio de la demora en el inventario.

O sea, lo mejor sería que los datos tuvieran registros, pero son pocos. Entonces se crea una especie para intentar que haya más capacidad de almacenamiento en memorias rápidas, pero no hay costo a los registros. y a su vez el caché de nivel 2 era una idea haya más memoria rápida capaz que no tan rápida como la de nivel 1 ni tan corta como el registro pero rápida y no tan cara como las otras entonces todos estos niveles lo que buscan es tratar en lo posible de alojar en las memorias más altas de la escala geárnica los datos que yo usé más frecuentemente, los datos más utilizados porque porque de esa forma voy a obtener una ganancia mental en el rendimiento y una ecuación, un balance económico razonable.

No voy a estar invadiendo tanto miedo en lo que es la máquina, pero de tal forma este rendimiento va a ser razonable. Bien. La jerarquía de memoria. Primero, principio de localidad. ¿Qué es el principio de localidad? El principio de localidad, en definitiva, es la enunciación de lo que acabamos de decir. Lo interesante sería que yo pudiera tener en las partidas altas de memoria aquellos datos que sean más utilizados.

El principio de localidad tiene dos variantes. La localidad espacial y la localidad temporal. La localidad espacial significa que Un programa típico tiende a usar datos que están próximos en las direcciones de la memoria al cristal, santón y trono. O si quieren. que los programas tienden a usar datos que están próximos entre sí en algún momento.

Mientras que el principio de la realidad temporal dice que los programas típicos tienden a volver a usar un dato recientemente utilizado.

## 00:20:16 – 00:25:17

Esta afirmación, dicha en principio como característica del principio, parte del supuesto que el programa es un programa típico. ¿Por qué digo esto? Porque yo puedo definir un programa que no cumpla con la perspectiva de la realidad. ¿Eso es lo que viene a decir el otro? No. Un programa típico es un programa o un inconveniente. O sea, que si vos haces un programa como Torrent, que es un sistema de liberación de suelos, o haces un programa que se llama Imágenes, que tenemos tan divergentes como Amazon, esos programas tienden a cumplir el principio de la ley.

Ahora, si vos te propones hacer un programa que no lo cumpla, lo podés adoptar. ¿De acuerdo? ¿Y por qué esta afirmación es cierta? Porque es ahí donde se conviene las dos características que tienen los programas. ¿Qué suelen trabajar los programas? ¿Qué tipo de datos suelen trabajar los programas? Suelen trabajar redes distintas o estructuras tipo array. O sea, arraigo de una dimensión, de otra dimensión, de otra estructura, donde yo recorro el arraigo. Por lo cual, el próximo, o sea, la división del peso del elemento, el arraigo es la contigua a la división del material.

Eso es la totalidad real. Y yo le voy a decir por ahí. ¿Por qué? ¿Por qué? ¿Por qué? ¿Por qué? ¿Por qué? ¿Por qué? Como ustedes vieron en el programa, se usan frecuencias de mínimos. Se usan estructuras tipo while y estructuras tipo for.

Entonces, cuando yo estoy viendo un while, por ejemplo, las instrucciones que estoy ejecutando vuelven a ser las mismas. ¿No? Entonces, las instrucciones también están en la memoria. Tiendo a repetirlas. Por supuesto, si yo tengo un programa que no es un minúsculo, no es un core, no es un wire, ¿no? Que no uso arrays. Pero resulta que la mayor parte de corrales, en particular las que van con el maillot, con el filbe, tiene buques, ya sea guayas, capos, y tiene aloes. O sea, los corrales típicos cumplen en mayor o menor medida con el porcentaje de calidad.

¿Se entendió la base de esto? ¿Se entendió? Digamos... ¿Qué significa que implica el principio de la realidad? Implica que hay dos características. Una característica temporal y una característica espacial. Que hace que, si yo no puedo meter acá, la mayor cantidad de datos antiguos y la mayor cantidad de distribuciones de un núcleo, el acceso va a ser a la masa inicial.

Si no puedo hacerlo todo acá, capaz que lo puedo hacer acá. Y si no puedo hacerlo acá, tendré que hacerlo acá. Y si el programa no me entra en memoria porque es tan grande mi programa, tendré que usar un sistema de paginados, que es un tema que ustedes van a ver en las materias de los narrativos. El sistema de paginados es lo que le entece a la máquina. Cuando uno tiene muchas tareas abiertas en un sistema de tareas, como son los algoritmos o los hegelinos, la máquina tiende a reaccionar más lento, especialmente si yo conmuto una ventana a otra.

Si me paso a hablar de ventanas, de una cantidad de ventanas abiertas en función

## 00:25:17 – 00:30:18

de ventanas, se tendrá que notar que las plataformas de la máquina se desgarran y que la visita del pico está completamente extendida. ¿Por qué? Porque está pasando esto. Mis programas son tantos, tantas ventanas abiertas, que no están acá. Y por tanto están acá. El vicio y el rato. Es lo que se llama el sistema marginal. Eso simplemente lo mencionamos, que también es una oportunidad cuando vean asignaturas de sistemas creativos. Bien.

¿Se entendió hacernos el tema y el concepto del principio de realidad? ¿Cómo se puede aprovechar para que una jerarquía de memoria le permita funcionar más rápido y más bien? ¿Entendí eso? ¿Sí? Bien. Vamos a ver un poco de terminología. Vamos a decirles lo que están diciendo. y se aplica a esta temática de jerarquía de moda. Primero, terminamos definiendo que no refiero a los negocios musicales, en este caso, que se refieren a el suceso de quien contrae.

el dato buscado en el nivel de caractura de memoria de la página. Y en particular, típicamente se usa para referenciarse un hit en el callejero. Pero en tonos generales es encontrar el dato en el nivel de seguimiento. Por ejemplo, voy a decir que tengo un hit de nivel 1, de calle nivel 1, si el dato que hace el bug quiera acceder ya sea instrucciones, o sea, la variable, la regla, lo que sea, no encuentra en el taller del bug. Por el contrario, un miss es lo que ocurre cuando No lo encuentro. Cuando yo intento encontrar el dato en un cierto nivel de energía, no lo encuentro. ¿Qué tengo que hacer en ese caso?

Tengo que ir a buscarlo a nivel interior. Donde puedo cubrir un bit, o puedo ir a cubrir otro miss. Entonces tengo que buscarlo a nivel interior. Cada vez que tengo un miss, tengo que ir bajando en la cartilla de poner para intentar encontrar bien luego tengo el hit rate y el miss rate que son términos relacionales el hit rate es la tasa de aciertos la tasa de éxito que tengo de buscar un dato en el nivel que yo lo estoy buscando y encontrando. Y la tasa de desaciertos, por no encontrar el MIS, es lo mismo que aplicado a los cuadros.

¿De acuerdo? ¿Por qué es importante que sean ustedes la tasa de aciertos? ¿Por qué va a estar relacionada la raza de acierto de una geometría, de un sistema de geometría? ¿Por qué va a estar relacionada la raza de acierto de una geometría? Para el tiempo no es como la búsqueda en sí, sino para el tiempo porque el acceso, que viene más abajo, es muy lento. Vamos a ver que las búsquedas esas son instantáneas.

El problema es que a mí me cuesta más, entre comillas, ¿no?, acceder a la llamada principal en términos de tiempo de acceso, de cuánto demora para llegar a la búsqueda. Efectivamente, la tasa de HIP, que es la tasa de acierto, influye fuertemente en lo que es el rendimiento general del sistema de memoria, y el rendimiento del sistema de memoria pasa directamente en la reforza

## 00:30:19 – 00:35:20

del rendimiento de la computadora, es decir, qué tan rápido ejecuta el programa. El min-ray asociado a una compapidad exacta, porque el objetivo del min-ray aquí es igual, es 1 menos el min-ray. Otro término. El hit time. El hit time es el tiempo en caso de cierre. O sea, es el tiempo que demora en leer el dato del nivel de terapia donde se encuentra. Y finalmente tenemos el mismo enalquismo.

Que es la penalización por no encontrarlo allí y encontrarlo en el nivel siguiente. Como dijimos, normalmente las velocidades de acceso y la recta jerarquía de la memoria son significativamente distintas. Estamos hablando, principalmente, de algún órgano de magnitud. Cuando acá se habla del órgano de magnitud 10, Y ese es un orden común. Entonces, puede suceder que acceder al carácter nivel 2 esté en el orden de nanosegundos, de algunas decenas de nanosegundos, y al acceder al principal esté en centenas de nanosegundos.

¿Por qué? Lo mismo para el carácter nivel 1, que está en nanosegundos, y el carácter nivel 2 está en dos decenas de nanosegundos. Entonces lo que se cumple es que mi penalidad normalmente es mucho mayor que el fictario. Y por eso es que nos interesa tener un compromiso. Porque cada vez que le erro tengo que pagar el precio de tener que buscarlo más abajo en la jerarquía.

¿Sí? Por la forma en que construyo la jerarquía de memoria, esa variación se da siempre. O sea que, se acuerda técnicamente que un MIS me cuesta el orden de por lo menos 10 veces el tiempo que me costaría un KIT. ¿Sí? Entonces, si yo quisiera estimar de qué orden sería el tiempo de acceso promedio, el average, el tiempo promedio de acceso a la memoria, El tipo promedio es el que combina cuando tengo aciertos, cuando no tengo aciertos.

Y por ahora procedemos a identificar el tema que tenga solamente la regla principal y un caché y hacer el grupo para clasificarlo. ¿Cómo sería posible calcular la discusión de algunos parámetros? Este abre la llave, el tipo promedio. Sí. Básicamente, el tiempo promedio sería el key time. Porque el key time no es cierto, es el key time. Prácticamente, si le enfoque el tiempo de acceso en él. ¿Pero qué pasa? Hay una cantidad de acertos que pago el peso adicional.

Como se cumple la relación, yo puedo simplemente ponerla así. Como misRey por misRey. Entonces fíjense en la fórmula.

## 00:35:24 – 00:40:25

Esta forma me dice que el tiempo promedio, o sea el que va a ser efectivo, está formado por el kick time, que es el tiempo de acceso a un nivel más alto, más la tasa de fallos que se va a encontrar por la realización de un parque. A mí qué me interesa. Me interesa que el average time sea qué, sea cómo. Bajo, lo más posible. Con lo cual, si el mix es delante, es un tema que tiene que ver con la construcción de la memoria. Y está determinado por el precio de la memoria. Y el hit time también es el tiempo a que se da la memoria más rápida.

¿Cuál es la línea que puedo trabajar? Claro que el Miss Right, o la tasa de no acierto, o lo que es lo mismo, trabajar en la tasa de acierto, porque el ritmo está vinculado. ¿Y cómo logro hacer el Agra Strike lo más bajo posible? ¿Qué tengo que hacer con el Miss Right? Tengo que hacerlo lo más bajo posible. Eso significa hacer el Hip Right lo más alto posible. Entonces, los diseños del sistema de estrategias de Moley, en particular los diseños del sistema Cagé, lo que buscan es maximizar, a un costo razonable, el hit-break. Voy a dejarles que ese restyle sea lo más bajo posible y me deje a mayor performance.

Y digo maximizar en el razonable, ¿por qué? porque muchas cosas que ocurren cuando uno se enfrenta a problemas de ingeniería, a veces el costo de mejorar apenas un hit rate es tan alto que no es conveniente. Normalmente estos sistemas No son lineales, ¿qué quiere decir? Que no es, yo tengo una memoria de tal tamaño y tal arquitectura, le pongo el doble y obtengo el doble de hit rate. No funciona así. Supongo que va completo.

No es lineal. Entonces, ¿qué pasa? Pasa que a veces le tengo un hit rate del 96%, Y lograr un título en el 97, me cuesta el doble que lograr en el 96. En plan... ¿Qué es lo que no puedo conseguir? Me quedo con el 96. ¿No? Ahora, si ya, en vez de tener el 96, llevo hasta la mitad del dinero, vamos a tener 50% de los puestos. Entonces ahí, ya, bueno, tengo que pensar.

¿No? Ahora, uno se ve enfrentado a este tipo de diseño porque las cubas no son lineales, no hay, yo sigo regando en un muro, sigo regando en un CG y sigo subiendo desde acá, o sea, por cuba del tipo, así todo. Con lo cual, eso en edición de diseño, quiero que hagan. Pero aquí lo peor de todo, es una edición de diseño complicada. ¿Por qué? Porque recuerden lo que dijimos hace un rato. lo que decimos hace un rato es el principio de localidad aplica a programas típicos pero además el hit rate o el miss rate también depende del RAM no es algo absoluto del sistema de memoria ¿por qué?

Piensen ustedes, por ejemplo, que yo tengo un programa suficientemente chico tal que todos sus códigos y todos sus datos entran en el cachete virtual. ¿Cuál es el hit rate de ese programa? Es casi 1, casi 100%. O sea, ¿quién Tiene la máxima forma posible. Ahora, supónganse que yo escribo un programa que maneja una raíz tan grande que nunca logró tener el elemento de la raíz que había usado antes

## 00:40:25 – 00:45:25

en el siguiente loop. ¿Qué va a pasar con el programa? ¿Qué es lo que va a tener? Bien, pues el problema es que, desde el tema de los liberales y de los liberales, se puede estimar para programas probados. Pero el trabajo medio va evolucionando a medida que evolucionan los recursos de programación, a medida que se utiliza cada vez herramientas de mayor nivel de extracción y por tanto, quizás menos preocupadas por los temas de plataformas, o se ve calibrado mucho más el automatismo y los compiladores de hacer eso, con lo cual es un tema bastante complejo el asunto de diseñar los sistemas nuevos.

Uno puede hacer, digamos, estimaciones o diseños en función de los medios, en función de lo que es un programa medio y cada nivel de estático tecnológico de evolución. Nuestro otro tema es un tema de continua evolución. No hay un sistema de movilidad perfecto, es un variante del tiempo. Se tiene que ir cambiando. Como decíamos hoy, los primeros son los que ayer anunció el nivel, los dos niveles se van a estimar hasta los 20. Y posiblemente eso vaya cambiando. ¿Por qué? Porque se va intentando adaptar a la realidad cambiante de cómo son los programas.

Ya que estamos, hagamos un pequeño paréntesis para hacer esta reflexión. Cuando yo digo que una máquina, una computadora, es más rápida que otra, ¿qué estoy diciendo ahora mismo? O sea, la pregunta es, ¿ustedes pueden afirmar cada dos computadoras ¿Puedo afirmar que una es más rápida que otra? A ver, estoy entendiendo las posiciones. Bueno, yo diría que sí. Que sí. Probando una serie de test similares, digamos, en cada una, podría llegar a tener una especie de estándar, y bueno, y puede sojar.

¿Vale? Depende, ¿para qué? Depende de la experiencia. Bien. ¿Y las dos cosas son correctas o no? En fin... La computadora es más rápida o más lenta desde el programa que estoy usando allí. Como en realidad nadie puede tener, o muchas veces no tengo, un programa para probar, lo que me suele hacer es usar programas en baterías de test que usan, que eran internalizadas directamente donde se cobre la serie de programas y se promedia el rendimiento de esa serie de programas y se compara estos índices.

Hay muchos que dicen que la vuelta, que calcula, corre para el programa, que califica, digamos. Pero, sin embargo, ustedes anuncian otros factores. Yo creo que ustedes podrían decir que dos máquinas son máquinas para navegador. Ustedes al hablarme de la pizarra me dijeron que era una buena tarta, que era de la misma forma. Pero ¿qué es rápida para vos? ¿De rapidez es? ¿Qué es para vos rapidez? No, rapidez es la forma en que se hace, la sabía decir que era rapidez. Bueno, en realidad depende mucho de la rapidez que se hace. Aquí es una vez más restante, es más rápido, hay muchos programas.

Prácticamente yo entiendo por una rapidez más rápida, cuando el programa es más rápido, es súper muy tiempo. Los dos compañeros, digamos, realizamos la afirmación con dos opciones que solamente tienen que ser válidas. Dijeron, por un lado, que depende del programa. Y por otro lado, dijeron que hay una aproximación a evaluar la forma de los productos que se hace con una serie de

## 00:45:26 – 00:50:29

programas de test que intentan reflejar en su promedio lo que puede ser la actividad normal de un equipo. Ahora te digo que la edad de España está en un detalle importante. La frecuencia del reloj incluye eso de que el reloj son comparables. O sea, hubo en la realidad dos departamentos de procesamiento, por ejemplo, el de cita, la del MVP, a ver cuál es más rápida, por otro caso, por ejemplo, la de la CM, mil consultas, una base de datos de un tipo. O sea, que puede estar distinto, una puede ser un caso más grande que la otra. Vamos a considerar que estoy considerando las plataformas de sistemas más ánimos. Entonces, me voy a referir exactamente a la introducción de cálculos. No a programas que hacen solamente introducciones y no a sistemas ánimos.

También hay test paradisíacos, también hay test para hacer datos, también hay test que intenta, como decíamos, para elegir la máquina, qué tipo de test tiene que correr, hay test gráficos, hay test candidatos. Pero vamos a hablar de test geométricos, test de capacitación. Pero ya dicen ustedes que están probando, rapidamente. ¿Eso es algo que se ve en la memoria? O sea, en la memoria principal. Lo que yo digo es, obviamente, el sistema de memoria impacta en el córtex. Pero yo estoy pidiendo algo más que dejar algo en la memoria. ¿Qué estoy pidiendo de eso? ¿Tiene intuiciones? ¿Cómo está el compilador?

Sí, eso existe, pero ¿qué es la combinación de los datos? El compilador. El compilador se utiliza para convertir el código fuente en el computador. ¿Qué tan óptimo es el compilador? Es un trabajo que influye fuertemente en la administración. Para el ejemplo es una idea. Cuando se empezaron a desarrollar los 3 estándares de performance, a finales de los 80 y finales de los 90, hubo un sonado caso. Una máquina modificó sus performance, las modificó por 3, solamente corrigiendo el computador que usaba para el computador.

O sea, la misma máquina ayer volvía tres veces más lento que hoy, con simplemente una sintonización de su compilador. Y la sintonización de su compilador fue tan sencilla como cambiar la forma que guardaba las arrays de dos dimensiones en la memoria. El compilador originalmente lo guardaba a ponerle por... filas y la pasó por alto por columnas y eso hizo que una batería corrida en particular, que usaba matrices, tuviera una mejor performance de 3.000 veces. Y eso impactó en toda la batería de test para lograr una performance de 3.500 veces. ¿Por qué? Porque resulta que como un tema que vamos a ver en más detalles cuando el sistema de memoria guardaba la matriz la almacenaba en el caché por columnas y el compilador recobría la matriz por filas ¿Qué pasaba?

Cuando yo movía dentro de la columna, dentro de la fila, nunca encontró abajo el siguiente elemento en la calle. Tenía que descargar el móvil. Cuando cambió simplemente la forma coordenada de la matriz, ahora encontró abajo dos elementos de una columna en la calle, y no tenía que descargar ninguna de sus partes, así en la siguiente columna. Entonces, eso nomás, el compilador logró mejorar sencillamente la profundidad de la máquina. sin cambiar un solo circuito total. Por eso es que el tema de la performance es un tema muy complejo, tiene muchas listas y se sigue descubriendo lo que Dios nos insta sobre qué máquina es más rápida de que el pie, la máquina.

Las comparaciones que tenemos incluidas hoy son posibles comparando arquitecturas muy idénticas

## 00:50:31 – 00:55:31

y en ese caso, la densidad del reloj que mencionó hoy, sí determina el climático más atractivo. Pero en arquitecturas que sean levemente distintas, estoy hablando de algunas arquitecturas que tienen el mismo ser de instrucciones, arquitecturas que están en instalaciones distintas, como puede ser por ejemplo de la linea GOR, de la linea IL, de la correda del tel, de esa red planetina comparado con ese reloj, separado, en una de cuartas no te dan ninguna información de nada claro, si pusieron un I3, un I5, tampoco un I5 con ese reloj nos da un I3 entonces Es un tema dedicado, ¿por qué? Porque las múltiples factores que incluyen, que están en el diseño, tenemos que destacar en particular los calles que tiene la CTU, que influye, junto con los compiladores, en la forma de uso para edificar las noticias.

Bueno, seguimos entonces, cerremos el paréntesis y pasamos... Abarco un minuto del problema de cómo mejorar el acceso a las técnicas adicionales que tienen que ver con otras características La memoria es su propio sexo. El propio sexo es la memoria.

Es el grupo, ya vemos el total, entre que yo, yo soy secundario del GACP1, le plantea la dirección y el tipo de operación que quiere hacer de lectura a lectura y el dato que queda disponible para ser utilizado. Ese es el tipo de acceso. Pero el tipo de acceso está formado por dos tipos. el tiempo de transferencia que es efectivamente el tiempo que demora el leer o sea, el tiempo que demora la memoria en propagar más señales dentro del chip de memoria y hacer que el dato aparezca en la salida pero hay otro tiempo Es el tiempo de ciclo.

Es el tiempo de ciclo. El tiempo de ciclo es un tiempo que tengo que esperar antes de poder iniciar una nueva transferencia. O sea, yo una vez que logré leer el dato, para leer el siguiente dato, Tengo que esperar un cierto tiempo para que, de alguna forma, las operaciones que se hicieron en memoria, en particular, que esto tiene que ver mucho con memoria dinámica, se completen y la memoria esté en condiciones de poder ser accedida a la memoria. De poder darle una nueva dirección y una nueva orden en el futuro. Entonces, en realidad, obtengo dos tiempos. El tiempo de acceso total está formado por el tiempo de transparencia y el tiempo de ciencia.

Esto es el tiempo de acceso total. Hay algunas técnicas que permiten mejorar el rendimiento de memoria, aprovechando el hecho de que el tiempo no está transformado en realidad por dos

## 00:55:31 – 01:00:38

tiempos, el transferencia más el ciclo. ¿Cómo lo hacen? Mediante el sistema de bancos de los móviles. Yo tengo un acepto. Y ahora mi banco de memoria, en realidad, o mi memoria, la implemento como dos bancos separados, donde, por ejemplo, las direcciones impares están acá y las direcciones padres están acá, que van a ser las dos. El acceso siguiente, a la posición siguiente de memoria, que es la que en principio, de acuerdo al principio de localidad o reglamentancia, es vacial, va a ser la que voy a acceder a como vacial, la actual.

¿En qué vamos a guardar? ¿En el mismo o en el lado? En el lado. ¿Y entonces qué pasa? No, hay otros tiempos. Claro, ¿por qué? Porque puedo hacer aparte el tiempo de transferencia con el tiempo de ciclo. Yo accedo, le pongo 1, con el tiempo de transferencia y el tiempo de ciclo. Pero fíjense en que cuando lo yo termine de ver, está en condiciones de iniciar un nuevo ciclo de lectura. No fue basado sobre la misma memoria, pero sí fue basado sobre la energía 2.

¿Ok? ¿Qué logro con esto? Logro reducir el tiempo efectivo de acceso. el tiempo que yo veo en acceso, deja de ser la suma de los dos para hacer algo parecido al tiempo de transferencia. Por supuesto, acá hay que ver la relación que hay entre el tiempo de transferencia y el tiempo de ciclo. En función de esa relación, si como acá, si el tiempo de transferencia es mayor que el tiempo de ciclo, pero digamos que la mitad o sea Esto es de todos los objetivos.

Es un poquito mayor que el tiempo de referencia. Si el tiempo de ciclo es mayor que el tiempo de referencia, lo que tenemos que hacer es agregar más bancos, o sea, para tirar más, para elevarse la parte. En definitiva, dado un tiempo de ciclo y un tiempo de referencia del sistema de memoria, mediante la técnica de agrupar la memoria, el sistema de memoria, no importa cual sea, en bancos logro mejorar el tiempo de acceso efectivo a la memoria. Esto es complementario a lo que estábamos viendo de jerarquía. Esto tiene que ver con optimizar cada nivel de jerarquía de nuestro banco. Por ejemplo, en este banco Por supuesto, este tipo de esquema, donde hay un tiempo de transferencia, un tipo de ciclo, está mucho más vinculado a las metas dinámicas que las metas estáticas, con lo cual va a ser fuertemente importante en el sistema de memoria principal, que es el que está representado por los componentes dinámicos.

Mirá lo que hay es una función táctica El tiempo de acceso es casi directamente el tiempo de advertencia. No hay un tiempo de ciclo muy importante, con lo cual no se gana nada, porque se gana muy poco. Así que lo vamos, eso complica. Pero en la mecánica sí, sirve usar el truco que tiene el banco. ¿Preguntas? Bueno, entonces ahora sí vayamos de lleno

## 01:00:38 – 01:05:40

al tema de la memoria callejera. Como dijimos al principio, la memoria caché es en definitiva una memoria que se coloca en la CPU y las memorias por ahora bien a continuación vamos a considerar que hay que hacer un solo nivel Lo que digamos para un nivel de calle se aplica para los n niveles que vamos a tener. Ustedes no tienen ni idea. Las arquitecturas, las tecnologías de la nueva calle son iguales sin importar lo que sea. O las posibilidades electrónicas son iguales en cualquier nivel.

¿Ok? Entonces, ¿cuál es la idea atrás de la memoria caché? La idea atrás de la memoria caché es implementar un sistema que funcione de la siguiente manera. Cada vez que la CPU tiene un dato, tiene una dirección a acceder tiene un dato a ser leído o escrito, no importa si ese dato, entre comillas, es un valor de una variable en la estructura de datos o en la discusión. O sea, cada vez tiene un elemento de memoria para acceder si se da alguna situación.

Por ahora vamos a hacer el ejemplo de lectura, luego vamos a ver que en la CIS aplica a escritura, pero supongamos que el CPU tiene que acceder a un elemento de memoria en la documentación de dirección. El sistema de reglas llega a funcionar así. Primero, el sistema de memoria va a determinar Si ese elemento que la CPU quiere acceder está en este momento en la lengua de caché o no está. Si está, si el elemento buscado está, lo lee de la lengua de caché a velocidad de caché. A velocidad de HI.

Si el elemento buscado Si el elemento accedido a la CPU, a través de esta dirección, no está en la caché, va a ir a la memoria principal a leerlo. Lo va a traer a la CPU, pero además no va a escribir en la caché. Cuando lee la memoria, lo deja en la caché y lo pasa a la CPU. ¿Por qué imaginen ustedes que hace eso? Por el principio de la realidad. Por el principio de la realidad. El principio de la realidad dice que va a haber una tendencia a usar un elemento de molécula que haya sido recientemente usado.

Pero hay otro elemento que está en el diseño. El otro elemento es que en realidad este dibujo, si esto es M, si este ancho es M, este ancho, por ejemplo, es 4 o 8 o sea el bus de conexión de datos el bus de datos de la memoria calle A, la memoria principal es del orden de 4 es igual a 4 el bus de datos

## 01:05:41 – 01:10:43

entre caché, fuera de caché, etc. Entonces, en realidad, cuando vos vas a leer a la memoria el elemento simultáneamente que trae? Trae Tres elementos más. Los que están a continuación. Por los que están, digamos, en la cercanía. ¿Por qué piensan que hace eso? Por el principio de la realidad espacial. Escribe la calle por el principio de la memoria temporal y escribe más que lo que hace el grupo que dio para aprovechar el principio de la realidad espacial.

¿Por qué? Porque así, el próximo elemento que va a pasar en ese tribut probablemente sea cuál? El que está al lado del que crió recién. Pero el que está al lado del que crió recién, está detrás de la calle. Por lo tanto, mi primer miss va a dar luego 3 hits. Si la relación es 4 a 1. Si la relación es 8 a 1, va a dar... ¿Cómo se va?

¿Cómo lo descargas? Bueno, ahora vamos a hablar, porque ahora va a depender de las tecnologías. Esa pregunta la hacés y la respondes, porque aquí no vas a hablar. Bueno, tenemos una idea. Entonces, Tabarro, ¿no? Dijimos... Cuatro, un miss, tres hits. Ocho, un miss, siete hits. Pongo dieciséis, pongo treinta y dos, pongo dieciséis y cuatro, ¿sí? No, ¿por qué?

¿Eh? Es caro, estoy de acuerdo, pero supuestamente no fue tan caro hacer así. ¿Pero qué pasa? Me estoy alejando del principio de localidad. Entonces, a ver, la solución es el puerto de la memoria en el taller. Eso está tan ancho como la memoria. Pero eso me está alejando de todo. Aparte de ser caro. Y empieza a no funcionar tan bien el principio de localidad. Con lo cual, nuevamente, hay una solución de compromiso que tiene que ver con la economía.

Pero también tiene que ver con la efectividad que tiene eso. Me sale más caro ensanchar ese bus de datos. Pero no siempre voy a lograr la mejora de rendimiento que se corresponde con ese aumento de los costos. ¿Por qué? Porque empiezo a poner en duda el principio que había de ser. Algo que está próximo a 4 elementos es muy probable que funcione en realidad. Algo que está a 270 elementos es muchísimo. Además que tiene una raíz de 92 y... tráfico inútilmente a 270 elementos. Entonces, esto que se usa, se usa 4, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20 Y allí, lo que busca, o con lo que debería buscar, ¿qué sería?

¿Qué debería mostrar como objetivo? ¿Tiene palito? para que sea lo más rápido posible y más rápido posible. Esta es una sesión de compromiso en lograr un buen registro aéreo a un costo personal. Ese es el objetivo de todo diseño de la batalla, lograr un buen y mejor registro aéreo que pueda a un costo que no se le vaya Demasiado alto porque si no, en ese caso, la tributadora va a fallar.

## 01:10:43 – 01:15:45

Entonces, un tema que claramente influye, que es el de la mano, en este momento así, es relevante que la transforma en especie. Como ejemplo extremo, ¿Cómo ustedes pueden demostrar que esto es cierto? Con un ejemplo extremo. Si todas las memorias callé, tengo hit rate de 1. O sea que no puedo tener memorias callé muy grandes. Bueno, ya que son las realidades, y como las realidades no harían ¿Qué podríamos decir?

Para las bebidas actuales, que son del orden de un giga, los cachés que se estigan son de medas. O sea que hay una ración ahí de unos cientos, entre una tamaño y otro. porque, por ejemplo, un banano de memoria de 4 gigas es un caché de 64 megas. Es una unidad de como... 6.000, como 80.000 operaciones. A su vez vamos a hacer otros cachés de nivel 1 y nivel 2 también parecidos. O sea, un caché de nivel 1 está en el valor de los kilobytes, un caché de nivel 2 está en el valor de los cientos de kilobytes, y un caché de nivel 3 está en el valor de los megabytes.

¿No? Más o menos en eso va. Claro, porque acá se cumple el principio de que cuanto más rápido hay que poner, más caro es, por lo cual, irlo a poner menos. Y esa modación es cuando se cumple. Entonces, decidir el tamaño de una mercancía es un tema importante a la hora de definirlo. Pero también, nuevamente, aumentar el doble el tamaño de la mercancía no aumenta el doble de la mercancía. Llega un momento en que aumentar el doble de la mercancía aumenta un por ciento, un punto porcentual el hit rate, con lo cual basta. ¿Cuál es la relación con beneficio?

Es la de la sentimiento. Lo que decíamos hoy, capaz que tu flipo, la capacidad de memoria, haya gasto de doble, casi de plata, si paso del 95 al 96. En cambio, si hay un momento en que invertir se conviene, porque paso del 50 al 95. Quizás lo siento mi Estado, pero al siguiente no, porque yo logro un beneficio real. ¿Qué más influye? Influye lo que se llama la función de correspondencia. ¿Qué es la función de correspondencia? La función de correspondencia es cómo vinculo las distintas partes de la memoria con las distintas partes de la calle.

Porque, claramente, si yo tengo una memoria que es mucho más grande que la calle, porque la principal va a ser mucho más grande que la calle, en cada momento del tiempo una parte pequeña de la memoria principal va a estar en la calle copiada. ¿Cómo hago ese vínculo? ¿Cómo asocio las distintas partes en que yo puedo tener mi línea de memoria principal con lo que es la FG? Es parte del diseño, y como vas a ver en este papito, que hay distintas técnicas, distintas posibilidades para construir al menos tres variantes de funciones que corresponden, que generan también distintas relaciones construyentes. Después otro elemento que influye en lo que es un compañero, es el algoritmo de sustitución.

¿Qué pasa cuando yo voy, tengo un miss, voy a la memoria principal y voy a traer

## 01:15:45 – 01:20:45

Es el conjunto, lo que se llama esa línea de Cayenne. Esos cuatro elementos, lo que sea. Y la memoria está ocupada. La Cayenne, donde se tiene que ir eso, está ocupada. No está llena. Yo salgo de la realidad. Yo salgo de la realidad porque la memoria es la excusa. Bueno, hay más de un algoritmo. Pero, y sin duda, el que diga es algoritmo y incluye al algoritmo. Si saco lo más antiguo, si saco lo menos usado, si saco ormandómico, si saco lo que no sé, influye en el ejemplo. Eso es entonces una de las consideraciones del diseño original, es que elijo un algoritmo justo.

¿Ok? Primero que influye en la política de crítica. Acá el ejemplo lo vimos por lectura, sin embargo el escribir también será el fenómeno del caché. Y acá básicamente lo que hay que plantearse son dos cosas. escribo en la caché y sueno en la caché o en la caché la memoria. Escribir sobre una calle es más rápido. Pero, ¿qué pasa? Si yo luego voy a reemplazar, porque se me llevo la calle y tengo que reemplazar ese elemento, ¿qué tengo que hacer sobre el otro?

¿Qué tengo que hacer? Si le escribo al momento en que ocurre la expresión de escritura, o le escribo después, también influye sobre el escritura. Global, por ejemplo el global tiene que ver con, bueno, lo que incluye es con la penetración de este tubo. Por ejemplo, si yo lo escribo al reemplazo, capaz que tuve varias estructuras que lo que hice ayer, lo que hice ayer, y recién cuando reemplazo voy a la memoria principal. Eso, Como poética puede ser mejor, pero tiene también sus complicaciones, lo vamos a ver un poquito más adelante, cuando terminemos de hablar de las funciones de cobro.

Bueno, se atendió a todo. Y finalmente, otro elemento que incluye es el tamaño del bloque. Los sistemas de paracalle básicamente lo que hacen es dividir la memoria en bloques donde cada bloque Es del mismo tamaño que lo que podríamos llamar la unidad de transferencia de la misma calle. ¿Qué es esto? Es el tamaño del bloque, el tamaño de línea que conocemos hoy.

con medias grandes, pero tampoco demasiado porque estamos hablando de un principio de calidad. Todos estos elementos son los que juego para definir cómo es una memoria X. Entonces, vamos a ver ahora la función de correspondencia. La función de correspondencia hay de tres tipos, la más simple de todas es la que se llama mapío directo. Para ser coincidentes con las notas, los ejemplos, vamos a cruzar todo con una memoria de 16 megabytes.

esta es la memoria y vamos a tener una linea de 4 bytes y un tamaño

## 01:20:47 – 01:25:46

de 64.000 bytes Entonces, tengo el número principal que son en total 10 megabytes. La línea del caché tiene 4 bytes. Y el tamaño del re caché es de 64 kilobytes. Cuando digo que en memoria el caché tiene las líneas de 4 valles y tiene la transferencia en la línea principal del caché, se hace de 4 valles juntos. Ya se puede leer perfecto. Ese es el tamaño. Bien. Entonces.

La línea principal. y la calle. Lo que tengo que buscar, lo que tengo que hacer con la función de correspondencia es vincular cada bloque de memoria que va a ser alojado en la línea de calle Tengo que determinar cuáles van aquí, o sea, cuando tengo una cierta dirección de memoria, dónde van las calles. Eso es lo que llamamos un tema de geometría. Tengo que vincular las direcciones de memoria o los bloques de la memoria con la línea de calle. ¿Cuántas líneas tiene la calle? Gracias.

A ver, rola de clave básica. Tamaño de la calle. 64 pies, más. Tamaño de la línea. 4 bandas. ¿Cuántas líneas tiene? 16. 16. 16 líneas. ¿Entendemos qué, no?

64 cabellos, 4. Tienen que ser distintos. O sea, mi caché tiene 16.334 líneas. Ok. Acá son las 3 líneas. Son 16 cajas. Esto en principio, en principio, tiene 4 bytes de archo. Vamos a ver qué es lo que aparece. Entonces, en la función de paracondencia directa lo que sucede es que yo divido la memoria en bloques que cada bloque tiene el mismo tamaño que la calle Este es el bloque 1.

Y así. ¿Cuántos bloques de memoria tengo? ¿Un K? No, un mega. Un mega. Un mega. Y vamos a ver, tengo que

## 01:25:51 – 01:30:51

hacer 16 por 2 a la 20 Dividido 64 por 2 a la 10 Esto es 16 sobre 64 por 2 a la 10. Esto es un K y esto es un 4. Efectivamente es 256. Vamos a la próxima. Entonces, este último creo que de acá, ¿qué es lo que tiene? 250. 250. Entonces, en la función de mapeo directo, esto es lo que existe en el módulo que ocupa la posición...

Hablamos de la I. La condición I es, este es el objetivo acá en el punto 4A. Estoy considerando que esta dirección I Este desplazamiento del principio del bloque es a frontera de otro barrio, es una dirección múltiple de cuatro barrios. A este le va a corresponder este. que está exactamente en el mismo lugar. O sea que está a la misma distancia del principio del calle que lo que está es el bloquecito, es la línea, perdón, la línea del comienzo del bloque de denuncia.

Ahora bien, este que está acá, por ejemplo, es el 154. este que está acá, que también está ahí, en el principio de ese globo, ¿de dónde va a ir? Va a ir al mismo lugar. Entonces, primero, ¿cómo sé yo ¿Cuál de los dos está en el taller 1? Y en principio no tenemos cómo saberlo, salvo que guarde también en la memoria de taller, además de los datos, lo que le llaman el TAG.

Y acá va el número del otro. Por ejemplo, si hay un cero, Quiere decir que lo que está en la calle, en ese lugar, es una copia de esto que está en la memoria. Pero si hay un 254, lo junta el sexto. Si hay un 255, lo junta el sexto. Según uno de los tres, lo junta el sexto. y el pan lo sabemos que debería ser, debería llegar también a la calle. Fíjense que esta calle debe tener 32 bits por cada línea, o sea 40, hubiera 8 bits más que la realidad.

## 01:30:53 – 01:35:52

Entonces, fíjense cómo funciona esto. Bueno, si llegan a verlo, ¿cómo va a decir si está o no está? ¿Entendés? Con nueve índices. Porque alguno tiene que poner, digamos, la configuración de, pero no está nada. Ninguno. Pero mirámoslo así. Los 16 megabytes de memoria seleccionados son 4 bits. O sea, los 16 megabytes de memoria, 4 bits principales seleccionados.

Acabamos de decirlo, casi. 24 horas. Van del 0 al 25. Son 24 horas. ¿Qué? Estoy diciendo, para una edición de memoria, es decir, para una edición de memoria, es decir, para una edición de memoria, es decir, Vamos a ver el tamaño de la dirección, la cantidad de bits de dirección. Son 16 megabytes de moneda. Son 24 bits de dirección. Ahora, aquí yo voy a referenciar tres partes. Esta última parte es el byte.

Cuatro, nueve, seis, siete, ocho, nueve, seis, siete, ocho, nueve, seis, siete, ocho, nueve, seis, siete, ocho, nueve, seis, siete, ocho, nueve, seis, siete, ocho, nueve, seis, siete, ocho, nueve, seis, siete, ocho, nueve, seis, siete, ocho, nueve, seis, siete, ocho, nueve, seis, siete, ocho, nueve, seis, siete, ocho, nueve, seis, siete, ocho, nueve, seis, siete, ocho, nueve, seis, siete, ocho, nueve, seis, siete, ocho, nueve, seis, siete, ocho, nueve, seis, siete, ocho, nueve, seis, siete, ocho, nueve, seis, siete, ocho, nueve, seis, siete, ocho, nueve, seis, siete, ocho, nue Puedo tener el byte 0, el byte 1, el byte 2 o el byte 3 en la línea. Con lo cual, esto me va a decir, en los últimos dos bits de la dirección, me va a identificar cuáles son los 4 bytes de la potencial línea de caché donde encuentro ese que quiero.

Estamos acá considerando que los accesos son siempre a bytes. Estamos suponiendo que un delante es el de bytes. El cual se va saliendo por el izquierdo de la parte de abajo. Lo que hacemos es así. Los otros dos últimos bits me dicen cuál byte es el que yo quiero. Estos bits, que están acá, ¿qué van a decir? ¿Qué quieren? Vamos a poner el nombre que vamos a aplicar. Este es el tag y este es el link. ¿Por qué? Yo separé la memoria en 256 bloques.

Y por tanto, Las direcciones, o sea, el número de bloque, ¿a qué corresponde? Dentro de dirección, directamente dentro del móvil. Corresponde a las mismas indicaciones, ¿no? ¿Cuántos son las mismas indicaciones que tengo que usar para identificar el bloque? Ocho. con lo cual tengo el bit 17 igual y si sabes los 8 bits más significativos me dicen cual es el bloque en cual de estos lugares está el bloque, está el dato y los bits de en medio me dicen la línea En realidad es esto.

Esto es el offset desde el comienzo del bloque. El input es

## 01:35:54 – 01:40:56

cuántos bytes o cuántas líneas de 4 bytes tengo desde el comienzo del bloque. Ahora, como dijimos, que a cada distancia I del comienzo del bloque, le corresponde la línea I del caché. Eso es la línea de caché. Entonces, cuando la CPU inicia el ciclo de lectura, le presenta al sistema de memoria una dirección de 24 bits. ¿Cómo hace el sistema de demonios para saber si está en la calle o no? ¿O cómo piensan ustedes que hace eso?

Lo que hace es... Toma estos 14 bits en medio, 14 bits, 4 divisiones ¿Cuántos valores posibles son? 2 a la 14 es? 16k 16k ¿Cuántas líneas tiene el caché? 15 16k ¿No? Entonces, voy a la línea 16, a la línea pi del caché y comparo el tag almacenado en la línea 16 de la calle, ¿con quién?

Con los 8.000 más significativos de la dirección que está ascendiendo hacia el grupo. Si ese tag almacenado en la calle coincide con los 8.000 más significativos de la dirección que la CPU quiera acceder, ¿qué tengo? tengo un hit y por tanto clic aquí abajo leo el buy el 0, el 1, el 2 o el 3 de donde quiera que haya fíjense en que hay que tener cuidado con un concepto Yo no estoy buscando en la calle. Yo estoy comparando, y eso se hace en el mismo sitio rojo. Porque esto es, accedo a esa memoria por la dirección, la memoria táctica, comparo con un comparador de 8 bits, me da 2, sigo leyendo el caché, me da 4, voy a la memoria principal.

No se hace en el ciclo de Bloch. Se hace a tiempo de Bloch. No es el concepto de buscarlo. Hay una comparación directa accediendo del rey a tal para comparar directamente y de ser posible en el mismo ciclo sin mirar el hit, ya leí. O el ciclo siguiente, el pedo 2. Pero esa velocidad es de lujo, velocidad de magia, velocidad del reloj. ¿De acuerdo? ¿Se entendió como hace este mapa directo? Primero, la memoria principal la divido en bloques.

Cada bloque de la memoria principal tiene el mismo tamaño del caché. Y por tanto, si yo no lo tengo en 4 bytes, tengo la misma cantidad de líneas en cada bloque de emule que en el cachete. A cada bloquecito, cada emule, cada unidad de 4 bytes en el ejemplo. que dista I bytes del principio del bloque le corresponde la línea que dista I bytes del principio del callejón. Y eso va a ir para acá la otra vez. Entonces, cuando yo tengo una línea ocupada por un bloque de memoria o una línea de bloque de memoria, guardo los 8 bits adicionales en TAG, que son los bits más significativos de dirección y de distancia. ¿Para qué hago eso?

Para saber dónde están los TAG. Entonces, ¿cómo funciona? Cuando la CPU presenta una dirección

## 01:40:56 – 01:45:57

Con los 8 bits más indicativos voy a tener lo que sería el tag para saber si es o no es. Con los 14 bits siguientes obtengo la posición del caché donde debería estar ese tag. Y entonces accedo al tag en la posición i. indicada por sus famosos EDITS, y compara con un comparador de 8 EDITS, si es igual que los 8 mismas indicativos de la división de EDIT. Si coinciden, tengo un HIT, y por tanto accedo al PAG, indicado por los últimos HIT, y lo doy a EDIT. Si no me coinciden en el índice, les voy a dar el modelo principal y les traigo la línea completa del bloque que vamos a trabajar.

Sí y no. La caja de nivel 1 normalmente es de marzo. La caja de nivel 2 ya no es tan así, la caja de nivel 3 es de marzo. Pero acá ya vamos a simplificar, porque yo creo que lo que les quede claro a ustedes es que esto no es mecanismo de búsqueda, no es que me ponga a recorrer todos estos rastros. No, no, esto es, como decía Carlos, es instantáneo. Podrá demorar uno, uno y medio, o dos y tres rostros, o lo que sea.

Porque es una comparación de memoria y de compasión. ¿Se entendió esto? Si. Si. No. Bueno. El cargé siempre se aprovecha todo. Fijate por qué. Acá, si yo tengo un solo, si tengo el banco solo, mientras que acá, si tengo hasta la mitad, tengo un cachete. O sea, no cambia porque ya me acuerdo.

Bien, hoy hablamos de la política de reemplazo. ¿Cuál es la lógica del plazo de mínima memoria de ayer, el martes y el viernes? No, el último no. No, tampoco. Todo. No. Es acá y acá. No importa si lo usé, no lo usé, no lo usé. Nada, no importa nada. La lógica más simple de todas.

¿Por qué? Porque es la solución más simple de todas. Cada posición dentro del corte de memoria le corresponde una posición en el caché y no hay otra posible. Eso simplifica mucho la circuitería para hacer. Es un comparador de memoria. Ahora bien, ellos tienen el mismo corte. ¿Qué conocí? Salvo que mi programa entre todo en un blog de memoria, yo voy a estar continuamente reemplazando algunos latinos. Yo tengo una especie de datos que se me pasan un poco, por más que use un pedacito de ellas, Y bueno, como hay todos los lugares que me van a estar ocupando en el PSG, ¡pam, pam, pam, pam, pam!, me daban misa en el canal.

O sea, me daban muchísimo misa. ¿Por qué? Y bueno, porque es muy rígida la asignación que fui a hacer. Y capaz que era toda vacía la memoria. Y acá tengo una variable, y acá tengo otra variable. Y las uso con la mente. Y por más que la moneda esté vacía, me pasa lo mismo. ¿Se entiende? Por ejemplo, esta moneda sufre mucho si yo cambio de tarea muy seguido. Es poco eficiente. Lo vacío y cae esta situación.

O sea, me puse a llenarlo y cuando lleno, cambia de tarea, lo vacío y vuelvo. Y entonces, bueno, el juego directo tiene la ventaja de ser la más simple de construcción. Y la más barata, por tanto. Pero tiene un feedback no demasiado bueno.

## 01:45:58 – 01:51:02

Pero claro, en función del tamaño de la calle y en función del tamaño de la línea, puedo mejorar. Pero, de las topologías, del diseño y de las funciones correspondientes, en lo cual su rendimiento, su performance, no es del todo bueno. Bien, vamos a pasar ahora al trueno. El trueno es la totalmente asociativa o como se llama en inglés full asociativa En este caso el esquema es básicamente el mismo tengo el tag, tengo los datos tengo la memoria ahora tengo los padelotes y tengo la mini ahora Esto que está acá, que está de vuelta a una distancia libre del municipio de Orioque, puede ir en cualquier lugar de la ciudad.

O sea, cada conjunto de 4 bytes que el ejemplo está usando de memoria, cada bloquecito de 4 bits de memoria, puede decir cualquier linea que haya. En este caso, ¿cómo van a estar formados los 24 bits? de la dirección del elemento que quiere acceder a ese tributo. Es todo tal. Y acá tengo el barrio. ¿Por qué es todo tal?

Porque el concepto de la línea no tiene sentido, ¿no? ¿O está en cualquier lugar? Bien. El compañero que hace la tarta. Yo diría que lo corron acá, sí. Que corron 16.000 taxis para encontrar lo que está en la tarta. Según el exacto. No, en el mejor caso se podría decir mil siglos promedio, ocho mil siglos de máquina promedio para encontrar lo que encontraron. ¿8000? Sí, pero no. Eso es una mala cualidad.

Si quiero explicar todo esto, lo tengo que ver directo a la baja. Entonces, ¿cómo se construye? Esto se construye colocando acá una memoria asociativa. Los tags se almacenan en un tipo de memoria muy particular, que se llama memoria asociativa. Las memorias normales, yo me doy una dirección y me devuelven qué? Me devuelven el dato que está almacenado en la dirección. Las memorias asociativas, Son al revés. Les doy un tapo y me devuelven la dirección que están.

Y lo hacen en un ciclo de hora. ¿Cómo harían ustedes

## 01:51:02 – 01:56:00

esto? Es como poner un comparador a la salida de una memoria, y si vos tenés... vos tenés identidad 2, ¿no? Pensemos, ¿qué es lo que tenemos que iluminar? Encontrar, ¿cómo podemos iluminarlo? Por el mero. No, no podemos buscarlo. Buscar el concepto de buscar como recorrer, esto es lo que se llama honretar. Tienen que hacer un ciclo de error, saber si están acá.

Punto. ¿Y no pueden dejar tanto? No. ¿Cuántos ciclos van a llevar? No, nada. No, vos mirando no sabés bien. Gracias por ver el video Los datos son de 4 bytes.

Lo que llevan a comprar son los tags. Los tags son de 22 bits. Los últimos dos son para bytes, los otros 22 son para tags. Buscar. ¿Qué significa buscar? ¿Hacer qué? Comparar. ¿No? Ahora, si no puedo hacer comparaciones secuenciales en el tiempo, ¿qué le voy a hacer? ¿Qué? Para ellos.

Una demostración activa. Para resolver este problema, se construyen como 16384 comparadores en el mundo administrador. Puedo ser claro, porque es una circunferencia para nada. Imaginen que hacer un comparador de 2 bits y hacer 16384 de esos. Pero eso logra determinar en qué condición está. Porque o no hay un comparador de datos, o solamente uno de datos. ¿No? Porque por supuesto esto vamos a funcionar bien.

Si yo lo tengo aquí, no voy a estar de vuelta... No voy a estar de vuelta niña, ¿no? Tengo una tarjeta, ¿está? O sea, está listo aquí. ¿Entienden? Bien. ¿Qué ventaja tiene? Tiene una ventaja obvia, o sea, a lo mejor es condicionado a la oposición. Es mucho más flexible porque el colegial puede ir a cualquier lugar. Con lo cual, es mucho más eficiente porque, en particular, puede implementar políticas de reemplazo más eficientes.

Por ejemplo, ¿cuáles? Por ejemplo, Reemplazar el más antiguo, como reemplazar el menos usado. En abril directo no tengo chance. Tengo que reemplazar el que está ahí. Lo tengo a triunfar. Pero en memoria totalmente asociativa, puedo representar cualquiera. ¿Cómo se realiza esta asociación? Bueno, hay ahí una psicotería adicional que se pone, que es, por ejemplo, se le agrega un mito al contador. ¿No? Entonces, lo que se hace es que cada psicoterapeuta interpreta a ese contador.

Cuando lo escribo, lo compense. Eso es para el más antiguo. Para el menos frecuentemente usado, tengo un contador por hit. Entonces, también, me pico el menor de ese que es alto. Por supuesto, hay que tener la nómina. Es más fácil de explicar porque es un solo rango. En realidad, no se ha contado, simplemente es una técnica, esa reina, la inyección, la inyección y el

## 01:56:02 – 02:01:03

chaco. Vos dijiste que si el problema es una red muy grande, que la carga. ¿Qué pasa si ponés dos de esos, o más de esos, que también carga o ponemos otra red? Dos cachetes de ese mismo tamaño, ahí, a la misma altura. No lo entendí en todo el video. Vos tenés bien caminado con el proceso de formación, pero... Digo, este cachete, dos, tres, dos, tres, dos, tres, dos, tres, dos, tres, dos, tres, dos, tres, dos, tres, dos, tres, dos, tres, dos, tres, dos, tres, dos, tres, dos, tres, dos, tres, dos, tres, dos, tres, dos, tres, dos, tres, dos, tres, dos, tres, dos, tres, dos, tres, dos, tres, dos, tres, dos, tres, dos, tres, dos, tres, dos, tres, dos, tres, dos, tres, dos, tres, dos, tres, dos, tres, dos, tres, dos, tres, dos, tres, dos, tres, dos, tres, dos, tres, dos, tres, dos, tres, dos, tres, dos, tres Bueno, pero algo de lo que vos dijiste tiene sentido.

Yo creo que tenemos una conclusión en el corazón y sé qué vamos a hacer. asociativa de 20 vidas. O, por su nombre en inglés, 20-way asociativa. La M-way asociativa Esa es una asociación de compromiso entre las dos materias. La forma legislativa es muy cara por esas memorias legislativas y por las claves. Porque son muchas más cabezas para ello. La mapeo directo es muy básica porque para cada offset, para cada línea, tiene una sola posibilidad.

¿Este es el mapeo directo? Exacto. Hago N memorias de mapeo directo asociadas a este sitio. entonces lo que tengo es que si por ejemplo tengo de vuelta en memoria con bloque 0, bloque 1, bloque 254, bloque 275 en realidad esto cambió un poco hay que tener dos memorias entonces en vez de tener 16.000 líneas en la sola caché tengo 8 carillas en 2 calles o sea tengo 2 calles y 8 carillas cada una no cambié el tamaño de la memoria lo que estoy haciendo es dividiendo la memoria de la memoria en dos partes entonces cada una tiene ocho mil líneas dijimos que teníamos que ser mil líneas solo esto sigue siendo de cuatro bytes el tamaño de los datos pero ahora voy a cambiar que esto de acá va a tener más tamaño que esto de acá.

Si esto era 64k en total, ahora cada calle de mapeo directo tiene 32k. Con lo cual, ¿cuántos bloques tengo en la memoria total? Tengo el doble de que había en 2012. lo cual, esto va a partir de la zona C, a partir de la zona D Ahora bien, este que está acá, la posición I desde el principio puede estar

## 02:01:10 – 02:06:13

en esta I o puede estar en esta I O sea, ahora para cada elemento, cada bloquecito de 4 bytes de la memoria, tengo dos posibles lugares en la calle para guardar. Este lo sabemos que se paga dos días. Se puede hacer para cuatro, se puede hacer para ocho, se podría hacer para más. Típicamente son de dos, de cuatro máximo ocho. Por lo que vamos a decir ahora. ¿Qué? Exactamente. ¿Sabes cómo funciona esto?

De vuelta tengo que para mi dirección de 24 bits, Los últimos 2.000 siguen siendo iguales. Pero ahora tengo un TAC y tengo también una línea. Pero a diferencia de lo que era hoy, que lo borré, se trata de cuántos bits es el TAC. Ahora, en el ejemplo más breve de esto, hoy, en este caso de la línea, cuántos bits es el TAC. 8. ¿Y ahora son? 9. 9.

Con lo cual el tag va hasta el 16. Y ahora la línea, el pensar en la cosa es que son 300. Si el sistema se ha ido avanzando, ¿cuánto es entonces? ¿Y no podría haber hecho de 4, en realidad, 5 bytes? Dejar para 4 y 1 para mencionar un poquito de otro? ¿Eh? No. No. Porque ahora vamos a explicar, me parece que te estas confundiendo, vamos a explicar como funciona. Como funciona esto.

Dada una dirección que quiera observar la CPU, que tengo que hacer para saber que está en la calle donde. Tengo que ir a la linea indicada por el GPS de la dirección. y fijar y comparar este tag y este tag con los nueve bits más significativos de ellos tengo que hacer quizás dos comparaciones en cinco instantes para verlo y determinar si uno está o no está ninguno o con cuál está ya tengo que determinar si hay un hit y en cuantos dos hay hits si tengo hit leo la línea del caché y el barco del modelo equilibrado. Entonces, pasamos a hacer, y 100.384 comparaciones simultáneas en la aplicación precisativa, o de hacer una única comparación simultánea, que la mostré directo, pasamos a una comparación directa.

Que está mucho más amplia la mostré directo que la comparativa. Vamos a hacer dos comparaciones, o cuatro, u ocho en paralelo. Esa es la teoría mucho más simple que la que hemos estudiado. Y lo más interesante es que la diferencia en rendimiento entre un caché de ocho días nociativo y un total nociativo es especial. Estamos hablando de un 97% contra un 1,5% O un 95% contra un 97% Entonces, no vale la pena gastar un pronombre asesorativo porque lo que obtengo como mejora es el 0 Capaz que conviene el 4 respecto al 2 Ya de 4 al 8 hay que ser muy fanático de tratamiento, hay que tener muchas ganas. Y ya del 8 para arriba es casi despreciable la unión de los programas.

Siempre dijimos programáticos, todo promedio, todo eso. Siempre puede que un programa te haga pedazos pero no te hace nada de la gente. Siempre lo puede hacer. Pero si tenés el promedio, esto funciona. ¿Entendió? Bien. Entonces. Para terminar con el tema este. Esto es una pregunta sistemiótica, tres sistemas que son. ¿Está claro? ¿Si?

Lo que se usa actualmente es, en los cachés de nivel 1, que están en CPU, se

## 02:06:13 – 02:11:16

usa más o menos esto. En nivel 2 y en el nivel 3 se usa N vías asociativas, que típicamente tienen 2 vías, los que están en el CPU usan nivel 2, y tienen 4 ó 8 vías en el nivel 3. Esto es un tema de complicaciones específicas, básicamente. ¿Se acuerdan que es cuanto más simple es la implementación? Para completar el tema, nos falta detallar la política de escritura, o el nombre, digamos. La política de escritura posible son lo que se llama el right throw y el right pass.

El write-through es cuando escribo, cuando tengo un hit en la calle, escribo en la calle y además escribo en la participación. La política de write-back es cuando tengo un hit de escritura, solo escribo en la calle. Y por tanto actualizo la memoria en un momento del reemplazo. Lo que se llama writeback. Cuando voy a cambiarlo, lo repito. Inclusive hay una técnica de writeback mejorado que se usa lo que se llama el dirty bit, o bit de suciedad. Que es un bit adicional que se agrega al sistema de cache para indicar si esa línea fue modificada.

Porque si voy a reemplazar una línea no modificada, no la escribo. No tengo tiempo para revisarla, porque está revisada. Entonces, cualquier on-right que yo haga en una línea, prendo el delete, para forzar el buyback cuando sea reemplazada. Bien, esto tiene implicancias en Un problema que existe es la llamada coherencia del callejón. ¿Qué es lo que pasa? Todo esto funcionaría mal o algo, si la CPU fuera la única entidad que accede al patrimonio. Pero esta afirmación sigue rota, o sea, La CPU no es la única entidad que accede a la memoria en dos casos.

En los sistemas DMA y en los sistemas multiprocesadores, multi CPU. Los sistemas DMA quiere decir Memory Access. Es una forma de optimizar la transferencia de entrada y salida a memoria para bloques importantes, para los que preferimos información. Entrada, entrada y salida a memoria conviene usar el DMA. ¿Por qué? ¿Por qué no se acuerdan? La entrada-salida se accede con instrucciones de CPU.

Hago link y largo. Hago link para leer la entrada-salida y escribo la memoria. Leo la entrada-salida y escribo la memoria. La CPU hace dos transacciones. Una que lee la entrada-salida y cuarta memoria o al revés, lee la memoria y guarda la entrada-salida. Los sistemas de DMA lo que hacen es que la operación de transferencia ocurre directo entre la entrada y salida de la memoria sin pasar por el servidor. La entrada y salida, mejor dicho, del sistema de DMA toma el control del bus de memoria y lo maneja para hacer las transacciones de escritura por lectura, en función de donde esté la transferencia, sin que se truque el servidor. El otro ambiente donde tenemos problemas, posiblemente con este asunto, es en los sistemas que tienen múltiples CPU y en múltiples partidas.

Tengo una sola RAM, que es la principal, y tengo múltiples CPUs y múltiples cores. Tenemos múltiples núcleos y los múltiples cores. ¿Y cuál es el problema que aparece? El problema que aparece es el llamado coherencia del cache. Supongan que yo hice un hit y traje un bloquecito de memoria de mi caché.

## 02:11:16 – 02:16:00

Y yo lo estoy dando, lo estoy leyendo en mi caché, hit, hit, hit, hit, hit. Pero resulta que la entrada y la salida hacen de mirar y me escriben en la memoria principal, me escriben el mismo bloque que yo traje, la misma línea que yo traje de ayer. Si yo en el próximo hit sigo leyendo en mi caché, ¿Qué estoy haciendo? Estoy leyendo algo viejo, porque una vez que se falla, ya lo cambió la técnica del gobierno. Entonces, la forma de resolver eso, es la sala que llaman la técnica de Huss, es inútil.

La normación es hipocondrial, o sea, fichada. El sistema de Cayet está mirando las transacciones en el bus de memoria. Y cuando ve una transacción de DNA sobre una porción de la memoria que está en la Cayet, inhabilita la línea. y lo que hace es que la próxima vez del miss, o la próxima vez del miss, va a ir a demolir a la miss. Entonces es un truco para lograrlo. Es un truco muy mejor eso porque tiene que también hacer el right back, en caso de que sea right back es más complicado, porque tiene que hacer el right back de las partes que no modificó el EMA, pero que sí modificó ese truco.

Pero bueno, la idea básicamente es estar mirando qué pasa en el bus de memoria y cualquier cambio que hace el par. Los sistemas. Lo que pasa también es al revés. El DMA inicia una lectura sobre la memoria y si yo tengo política de write-through no tengo problema porque cada vez que escribí en la calle escribí en la memoria pero si tengo política de write-back tengo problemas porque puede estar actualizado en mi calle pero en la memoria no y la DNA va a leer lo que pasa con el disco y que está exportando a pie ¿no? claro que en ese caso lo que hace es frena la DNA hace el write-back y libera el de acá para que termine el proceso.

¿Se entendió? Y luego si tenemos muy difícil de ver, tiene una complicación adicional. Comparte el escasez. No, no comparte el escasez, tiene que hacer lo otro. con parte de la Cámara Principal, por tanto, por eso estoy convencido en este tema. Y no alcanza a ser un buceo núcleo del buceo memórico, porque los sitios políticos de Rayback están escribiendo sus calles y pueden estar actualizando el mismo tapón los 12 segundos de pendiente. Entonces, en ese caso, sus antenas están más complejas. También se fijonea el bus del caché del otro circuito. Por eso es que si no es muy pesador, son complejos de manejar, ¿no?

Porque todos tienen que mirar todo con todo, para saber la forma en la que van a ir. Se resuelve más fácil si son write-through. Porque si son write-through, alcanza con el irti, con el prong. Alcanza con hacer un docking clásico que es, por ejemplo, el mate con write-back. Y el writeback es mejor que el writethrough, porque si no tengo el penalti de la lectura que escribo. Entonces, es mejor usar writeback. Pero el writeback es más complejo porque va a ser... Tengo que estar mirando todas las acciones que ocurren en todos los calles.

Es decir, tengo que poder visualizar. ¿Ok? Bien, preguntas. Así que se los espero el viernes para consultas de paso. Acuérdense de ser inquietos.
