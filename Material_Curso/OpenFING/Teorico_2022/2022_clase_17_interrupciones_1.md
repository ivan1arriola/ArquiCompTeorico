---
id: "T08_2022_clase_17_interrupciones_1"
curso: "Arquitectura de Computadoras"
categoria: "por_tema"
tema_codigo: "T08"
tema: "Entrada/salida, interrupciones y DMA"
tipo: "teorico_2022"
anio: 2022
numero: 17
titulo: "Clase 17: Interrupciones I"
duracion: "02:11:05"
fragmentos: 26
subtitulos: 1818
palabras: 13494
fuente_vtt: "OpenFING/Teorico_2022/vtt_originales/2022_clase_17_interrupciones_1.vtt"
archivo_jsonl: "OpenFING/Teorico_2022/2022_clase_17_interrupciones_1_fragmentos.jsonl"
fuente_drive: "https://drive.google.com/file/d/17tyTypunyB8MuiUVCoUhmvVBDFKdFdBz/view"
---

# Clase 17: Interrupciones I (2022)

- **Tema:** T08 — Entrada/salida, interrupciones y DMA
- **Tipo:** Clase teórica (2022) | **Año:** 2022 | **Duración:** `02:11:05` | **Fragmentos:** 26 | **Palabras:** 13494
- **VTT original:** `OpenFING/Teorico_2022/vtt_originales/2022_clase_17_interrupciones_1.vtt` | **JSONL RAG:** `OpenFING/Teorico_2022/2022_clase_17_interrupciones_1_fragmentos.jsonl`

> **Nota para agentes de IA:** Transcripción automática depurada en párrafos sin invención ni corrección académica del texto hablado. Contrastar términos técnicos contra `02_Apuntes_Teoricos/` y citar `id` + marca temporal.

## Índice de bloques (5 min)

| Bloque | Rango | Palabras | Inicio texto |
|---:|---|---:|---|
| `p001` | `00:00:00 – 00:04:58` | 600 | Bueno, hoy me toca un tema complicado. Interrupciones es el nombre, es el ú... |
| `p002` | `00:05:01 – 00:10:03` | 525 | Para aproximarnos al tema, para tratar de... y comenzar a digerir este asun... |
| `p003` | `00:10:03 – 00:15:06` | 505 | ¿Cada cuánto tiempo ingresa una nueva letra, un nuevo carácter en ese texto... |
| `p004` | `00:15:06 – 00:20:11` | 611 | La empresa se llama TextEdit, S-A, y entonces solamente hace edición de tex... |
| `p005` | `00:20:11 – 00:25:13` | 593 | Entonces, una de las motivaciones es lograr sistemas multiusuarios en forma... |
| `p006` | `00:25:16 – 00:30:16` | 501 | Preguntas? Se entendió hasta ahora? Bueno. Entonces. Si bien el concepto di... |
| `p007` | `00:30:16 – 00:35:19` | 467 | mecanismo... Así, sale así. por lo menos termina de leer la frase. No es qu... |
| `p008` | `00:35:19 – 00:40:20` | 559 | No está porque si no, me parece que lo que voy a decir no lo haría, pero es... |
| `p009` | `00:40:21 – 00:45:22` | 517 | Que CPU Rodríguez era aplicado, muy estudioso, responsable. Casi ni parece ... |
| `p010` | `00:45:22 – 00:50:23` | 541 | dispuesto a atenderla, con lo cual va a terminar la frase que está leyendo,... |
| `p011` | `00:50:28 – 00:55:31` | 572 | va a atender la puerta a C.P. Rodríguez. Supongamos que mientras está... Mi... |
| `p012` | `00:55:31 – 01:00:29` | 483 | Así, en la puerta 1. ¿Qué hacemos? Y bueno, vamos a la puerta 1. Atiendo a ... |
| `p013` | `01:00:33 – 01:05:36` | 533 | Es provocado por un agente externo. O sea, no es algo que la CPU lo haga po... |
| `p014` | `01:05:36 – 01:10:42` | 565 | controladores de entrada-salida tienen una salida de pedido de interrupción... |
| `p015` | `01:10:42 – 01:15:43` | 531 | esto, o aquello. Y si el programa, si la rutina de atención no hace eso, él... |
| `p016` | `01:15:44 – 01:20:43` | 531 | como este todavía no había bajado, este en realidad, este fue el 1, este es... |
| `p017` | `01:20:45 – 01:25:42` | 400 | Y ahí comienza el mecanismo de atender el pedido. Y al igual que nuestro pe... |
| `p018` | `01:25:46 – 01:30:48` | 449 | Bueno, el mecanismo equivalente de los auriculares de C. Pedro Rodríguez en... |
| `p019` | `01:30:50 – 01:35:52` | 592 | No más, para leer el registro de estado del controlador, precisa el registr... |
| `p020` | `01:35:52 – 01:40:49` | 495 | enciende, arrancan siempre con las interrupciones enmascaradas. O sea, no a... |
| `p021` | `01:40:56 – 01:45:59` | 463 | Por ejemplo, la CPU tiene ocho entradas de pedido de interrupción. Entonces... |
| `p022` | `01:46:00 – 01:51:02` | 575 | al primer controlador y el controlador a su vez tiene una salida de Int A q... |
| `p023` | `01:51:02 – 01:56:00` | 395 | de los microprocesadores. El líder del mercado de los microprocesadores de ... |
| `p024` | `01:56:04 – 02:01:08` | 529 | solamente recibe lo que llama IRQ, Interrupt Request. O sea, tiene entradas... |
| `p025` | `02:01:08 – 02:06:10` | 468 | Entonces, cuando tengo la identificación por software, la rutina de atenció... |
| `p026` | `02:06:10 – 02:11:05` | 494 | compañero. Porque acá solamente me tengo que acordar de cuál fue el último.... |

---
## 00:00:00 – 00:04:58

Bueno, hoy me toca un tema complicado. Interrupciones es el nombre, es el último de los temas vinculados a los conceptos asociados a la arquitectura de Von Neumann. ¿Se acuerdan que habíamos hecho una lista de los elementos que caracterizan acá de implementación particular de la arquitectura de Von Neumann? Y así revisamos el el set de instrucciones, el formato de instrucciones, el set de registros, los modos de accionamiento, cómo maneja de entrada a salida. Y bueno, interrupciones es una de esas características. Y digo que es un tema complejo, posiblemente sea el segundo tema complejo del curso.

Yo les dije que uno de los temas complicados del curso de vista conceptual era representación interna de datos. Porque parece sencillo, pero no lo es. Este ni parece sencillo ni lo es. Este caso es mucho más directo. ¿Y por qué pasa eso? Bueno, creo que también ya les dije que nosotros aquí en arquitectura nos dedicamos a estropearle lo que ustedes venían aprendiendo hasta ahora y lo que venían enseñándole nuestros colegas de programación especialmente. Y por llevarles la contra a los colegas, Nosotros acá le decimos que, por ejemplo, los programas nunca terminan.

Y, bueno, justo este tema rompe otro de los paradigmas que ustedes tienen instalado cuando escriben programas. Cuando ustedes escriben un programa, asumen que la sentencia que se va a ejecutar a continuación de la actual es la que está a continuación del código. O sea que si yo tengo, pongámosle, I++ A igual I, lo siguiente a la ejecución de esa sentencia I++ va a ser A igual I. Lo cual parece bastante obvio, bastante evidente, porque en el medio no tengo ni siquiera una condición de control que me podría mandar para otro lado.

Bueno. Eso justamente es lo que vamos a desmistificar en la clase de hoy. Porque el tema interrupciones justamente viene a decirnos que en realidad eso no es así. En la práctica, eso que acabamos de decir, que parece bastante conocido, bastante obvio, no es cierto. Y entonces... Entender, capaz que entender el mecanismo y cómo funciona y ahora vamos a explicarle y bla, bla, bla, se entiende. Pero plasmar eso a nivel conceptual en las cosas que están ocurriendo, porque posiblemente sea el primer choque frontal contra el paralelismo que ustedes van a tener en la carrera.

Después se van a dar más adelante de vuelta, porque hoy por hoy en realidad... convengamos que todos los sistemas que se desarrollan son paralelos. O sea, tienen un grado de paralelismo. En particular porque desarrollan con interfaces gráficas. Y las interfaces gráficas requieren de un grado de paralelismo, requieren de hilos y múltiples hilos corriendo y todo tipo de cosas que implica paralelismo. Pero en la programación más clásica que ustedes vienen aprendiendo, posiblemente esta sea la primera vez que tienen que pensar en múltiples cosas que ejecutan al mismo tiempo, al menos en el macro tiempo. Las computadoras que tienen un procesador, que tienen una CPU, con una única CPU, con una única unidad de ejecución, por decirlo así, solamente en cada momento del tiempo, solamente pueden estar ejecutando una instrucción.

que es la que corresponde en ese momento. Pero si uno mira en el macro tiempo, puede suceder que en realidad estén ejecutando múltiples programas, es lo que se llama la multiprogramación, ¿no? E incluso estén atendiendo a múltiples usuarios, lo que se llama sistemas multiusuarios, ¿no? Para lograr eso, entre otras cosas, se requiere el mecanismo de interrupciones, que es lo que vamos a tratar de ver en la clase de hoy y en la del viernes.

## 00:05:01 – 00:10:03

Para aproximarnos al tema, para tratar de... y comenzar a digerir este asunto del paelismo, de las cosas que no ejecutan en el orden que uno cree que ejecutan, todo eso, vamos a tratar de entender la justificación de por qué a alguien se le ocurrió esto. ¿Por qué alguien vino un día y dijo, hagamos esto? ¿Cuál fue la motivación? Y para eso vamos a ver dos situaciones bien diferentes, pero que de una forma justifican la existencia de un mecanismo que dé mayor, llamémosle, eficiencia a los sistemas computacionales.

El primer caso que vamos a ver es el de llamémosle la diferencia de velocidades. Y aquí me refiero, cuando yo interactúo con el mundo físico, cuando yo interactúo con un usuario, Hay notoriamente una diferencia de velocidad en la capacidad de lo que puede un procesador, lo que puede una computadora ejecutar, versus lo que el ser humano, por ejemplo, puede hacer. Pensemos en el siguiente tema. Supongamos que yo diseño una computadora, construyo una computadora para oficiar de editor de texto.

Quiero hacer un editor de texto sencillo. Nada complicado. Simplemente para editar programas. Que me permite entrar texto plano. Sin características especiales, sin subrayado, sin destacado, nada. Es el texto plano. Entonces, esa computadora va a tener una terminal, un teclado y una pantalla donde yo voy a poder ingresar el texto. Bien. Bien. Supongamos, para fijar ideas, que cuento con un procesador chiquito.

Una estatura de partido sería algo que te dan por cambio, cuando no tienen cambio en el supermercado, te dan el chip este, más o menos de un MIP. O sea, un millón de instrucciones por segundo capaz de ejecutar. Una CPU que, poca cosa, solamente puede ejecutar un millón de instrucciones por segundo. Si hubiera dicho eso hace 30 años, me hubieran, este, matado él mismo, hubieran matado por un procesador de esos, pero bueno, ahora no es nada. Y entonces, pensemos en el problema. Estoy editando el texto. ¿Alguien sabe cuántos, qué tan rápido puede tipear una persona?

Una persona entrenada, o sea, un datiquilógrafo, alguien que está entrenado para digitar en un teclado. ¿Cuántas palabras más o menos por minuto es capaz de ejecutar? ¡Buenísimo! Conseguime de eso. Son unas 60 palabras por minuto. Más o menos, ¿no? Más o menos, 60 palabras por minuto. ¿Está bien? O sea que... Eso es más o menos lo que sucede. O sea, que es capaz de ejecutar a razón de... ¿Cuántas palabras por segundo?

Una palabra por segundo. Eso es típicamente una persona que esté medianamente entrenada para trabajar. Los que escribimos con tres dedos es mucho menos. Pero una persona entrenada puede lograr eso. ¿Alguien tiene idea más o menos cuál es el promedio de caracteres, el promedio de letras que tiene una palabra en el idioma español? Cinco. Más o menos son cinco. Entonces quiere decir que una persona que está entrenada para escribir texto puede escribir razón de una palabra por segundo, quiere decir la razón de cinco letras, Por segundo.

No voy a contar el espacio porque supongamos que es rápido porque lo da con el pulgar rapidito. Entonces, ¿qué quiere decir?

## 00:10:03 – 00:15:06

¿Cada cuánto tiempo ingresa una nueva letra, un nuevo carácter en ese texto que estoy escribiendo en la computadora? .2 segundos. O sea, 200 milisegundos. ¿OK? Ya que estamos hablando de 200 milisegundos, ¿conocen ustedes cuál es el tiempo de reacción del cerebro humano ante un estímulo? O sea, ¿cuánto tiempo pasa desde que yo recibo un estímulo, lo proceso y tomo una acción para responder al estímulo? Supónganse que yo les digo, digamos, cuando digo ya, ustedes golpean la mesa. ¿Cuánto tiempo pasa entre yo digo ya y ustedes hacen el golpe en la mesa?

¿Alguien sabe? No, poquito menos. 200 milisegundos también. De ese orden. ¿No? O sea que, de alguna forma está vinculado a la velocidad, más o menos, que tienen los buenos dactilógrafos, está vinculado al tiempo de reacción del cerebro. Y justamente... ¿Ustedes saben, por ejemplo, qué cosas entrenan los atletas que corren los 100 metros? Entrenan bajar los 200 milisegundos que demora normalmente entre el disparo, la alarma de que salía a correr y empezar a correr.

Porque 100 milisegundos que logren bajar eso, les puede significar ganar la carrera. Entonces entrenan a... reaccionar más rápido al estímulo de la alarma para comenzar a correr. Bueno, entonces tenemos situación en la cual una letra nos entra cada 200 milisegundos. 200 milisegundos, ¿no? La letra o el carácter entra en 200 milisegundos. ¿Cuántas instrucciones supone usted? Vamos a hablar a nivel de instrucciones de máquina. Pensemos en instrucciones simples de máquina.

¿Cuántas instrucciones podríamos decir que nos llevaría a colocar en el buffer del texto? Eventualmente tengo que insertarlo y mover algunas cosas. ¿Cuántas instrucciones podría llevarnos a acomodar esa letra en mi texto? Sos buen programador. Sí, 10, estoy de acuerdo, es si simplemente lo agrego al final de la lista. Pero si tengo que insertar, pongámosle que yo qué sé, me lleva 500, me lleva 1000, me lleva 10.000. Si somos pésimos programadores, me lleva 10.000 instrucciones. Bien, mi pobre procesador de un MIPS, ¿cuántas instrucciones puede ejecutar entre dos teclasos que yo apriete?

200.000, dijo el compañero por ahí, efectivamente, 200.000 instrucciones. Aún el peor programador que contrate para ser editor de texto, seguramente ninguno de ustedes, ¿no? Imagino. Le sobrearían algo así como 190.000 instrucciones, durante las cuales el procesador no está haciendo más nada que esperar que caiga una nueva texta. O sea, está perdiendo el tiempo en un loop, en un bucle, preguntando si hay una nueva tecla en el teclado. Accediendo a la entrada-salida, al controlador del teclado y preguntando, ¿tenés algo? No. ¿Tenés algo?

No. ¿Tenés algo? No. ¿Sí? 190.000 instrucciones. De pronto tiene algo. Sí, tengo algo. Y bueno, ahí gastó 10.000 en acomodar el texto. Si tuviéramos un programador un poquito más eficiente y lo hace en mil instrucciones, estamos hablando que tenemos 199 mil instrucciones inútiles, que no tienen ninguna eficiencia.

Entonces, si ustedes fueran fabricantes de editores de texto, ¿qué harían? Irían a la oficina de vuestro jefe y le dirían que... Tengo una idea, una idea brillante.

## 00:15:06 – 00:20:11

La empresa se llama TextEdit, S-A, y entonces solamente hace edición de texto. Bueno, pasa que me lo venden a un dólar y medio. Yo que sé, más chico no consigo, no sé. Les hago una anécdota chiquita porque es cierto, lo que yo digo es cierto y tomo siempre como ejemplo. ¿Se acuerdan que al momento que yo les mencioné unos primeros microprocesadores de Intel de 8 bits, el 8080, tuvo una competencia que fue una copia del Z80, que fue el más popular que hubo de microprocesadores de 8 bits. Los primeros Z80 que salieron al mercado costaban 380 dólares cada uno. Diez años después o 15 años después, costaban 1,25. Porque en realidad, los microprocesadores, ¿qué son?

Son propiedad intelectual. Después un poquito de plástico y un poco de arena de las playas, ¿no? O sea, básicamente, en materia de construcción, un poquito de oro, pues muy apenitas, apenitas. Entonces, 1,25 es el costo de producción, más el costo de embalaje, cosa más. Los 379 dólares adicionales eran haber diseñado eso. Bueno, supongamos que tenemos un Z80. Listo, no voy a precisar más. Más chico que el Z80 no conseguimos. Yo vendo y todo es de texto. Sí. Está bien, pero ¿qué otras cosas?

Sí. Lo ponemos a editar texto. Ponemos más una pantalla y un teclado. Ponemos otra pantalla, otro teclado, otra pantalla, otro teclado. Y suponiendo que son todos más o menos así de horribles programando y suponiendo que tengo un cierto overhead producto de tratar de sincronizar todo eso, podría poner hasta casi 20 terminales. O sea, con la misma computadora, en vez de atender a un señor editando texto, puedo atender a 20 personas editando texto. Eso está buenazo, ¿no? Bien. ¿Qué detalle tengo con eso?

¿Cómo lo haría a priori? Entonces diría, OK, bueno. Pregunto, ¿teclado 1 tenés algo? No. ¿Teclado 2 tenés algo? No. ¿Teclado 3 tenés algo? Sí. OK. Atiendo el teclado 3, trabajo en la computadora 3, vuelvo al teclado 4 y así sigo. Entonces voy en un...

lo que se llama un esquema round robin, donde voy dando la vuelta y preguntando por los distintos teclados. Y cuando tengo una tecla, voy a ir a proceso en la pantalla correspondiente y la muestro en la pantalla correspondiente. Está bien. Entonces, yo te compro la computadora para 15 terminales y corro el programa que va desde el teclado 1 al teclado 15. Ahora, el día que quiero poner 16 terminales, una más, tengo que agarrar. tomar el programa y recompilarlo. Tengo que agregarle el código para atender y preguntar por la 16 y hacerlo así. Entonces, es un esquema poco práctico ese de hacer la técnica de lo que se llama el POLI.

Esa técnica de preguntar Por si hay algo, es una técnica que no es muy eficiente y no es muy escalable. ¿De acuerdo? ¿Por qué? Porque necesito preconocer a todo, necesito cambiar el código cada vez. O sea, tengo una serie de dificultades con eso. La técnica de polling es... estar continuamente preguntando a la entrada-salida si tiene algo para ser procesado. Bien, justamente el mecanismo que vamos a ver hoy, el mecanismo de interrupciones, es una alternativa al mecanismo de Pauling, donde le vamos a pasar a la entrada-salida la responsabilidad de avisarnos cuando tenga algo.

Y que a su vez se identifique. Diga, tengo algo y soy tal. Eso me va a permitir una forma más eficiente de acomodarme a las distintas configuraciones del sistema y no perder tanto tiempo preguntando, además. Porque acá estoy preguntando. Eso es perder tiempo. Puedo ser aún más eficiente si en vez de preguntar, me avisan cuando hay algo.

## 00:20:11 – 00:25:13

Entonces, una de las motivaciones es lograr sistemas multiusuarios en forma más sencilla. Una de las motivaciones es aprovechar ciclos de instrucción desperdiciados en no hacer nada o en preguntarle a la entrada-salida, en poliar la entrada-salida, que pueden ser aprovechados en otras actividades. Esa entonces es una de las líneas que motivaron la aparición del mecanismo de interrupciones. La otra línea que vamos a mencionar como motivador es la sincronización de entrada-salida, que de vuelta está relacionado con la anterior, con el tema de las diferencias de velocidades. Por ejemplo, supongamos que en mi programa yo tengo que grabar un bloque de información a disco.

Y vamos a suponer que vamos a usar un disco tradicional, un disco electromagnético. Un disco electromagnético necesita promedialmente unos 10 milisegundos para encontrar y posicionarse en el lugar donde tengo que escribir o leer la información. Si bien es mucho menos que los 200 milisegundos entre teclas, 10 milisegundos también me permite ejecutar una montaña de instrucciones. Si yo hiciera, mi programa fuera, ok, vengo y mando a escribir, después me tendría que quedar en un bucle preguntándole al control de discos si terminó de escribir. Y durante los 10 o 15 milisegundos que demore eso, voy a estar no haciendo nada.

Por la misma razón, una razón muy similar a la que acabamos de comentar, es mucho más eficiente pensar en un mecanismo que mande el comando de escribir y la información de escribir al controlador de disco y le diga, cuando termines, avísame. En ambos casos, cuando el controlador de teclado avisa que hay una nueva tecla o cuando el controlador de disco avisa que terminó la operación que le mandé, ese aviso es un pedido de interrupción. Ese aviso se realiza a través del mecanismo de interrupciones. ¿Se entiende entonces más o menos por dónde viene la motivación? O sea, ¿qué es lo que nos conduce a que esto exista?

Aparte de torturar a los estudiantes de arquitectura, pero aparte de eso existe una razón práctica, una razón de eficiencia. A alguien se le ocurrió esto para ser eficiente. Y piensen que en definitiva lo que logran con esto es aumentar el grado de paralelismo del sistema. Como decíamos hoy, yo puedo agregar más terminales. Cada editor de texto, cada persona que está digitando cree que tiene la computadora para él. Pero eso no es cierto. En cada instante del tiempo sí es cierto, porque está atendiendo solamente a uno de las terminales. Pero en el macro tiempo es como que la computadora estuviera distribuida, estuviera segmentada en múltiples computadores.

Y para el caso de entrada-salida, lo que permite ese grado de eficiencia también es dedicar al CPU a que haga otras tareas, que haga el multitasking O sea, ese proceso que pidió la entrada-salida, que pidió un acceso a disco, lo que sea, mandar algo por el controlador de red o cualquier cosa, da lugar a otro proceso que tenga necesidad de ejecutar y ejecuta. Y cuando viene la alerta, bueno... Ahí sí va a entrar todo un tema. En las máquinas que son multitasking y que son multiusuario, hay un sistema operativo que es el que maneja todo eso y que ustedes van a estudiar en la asignatura correspondiente. Aquí nosotros nos vamos a focalizar solamente en el mecanismo de interrupción, de cómo funciona.

Ustedes después en sistemas operativos van a ver el mecanismo de interrupción es aplicado a cómo funciona. utiliza ese mecanismo el sistema operativo para justamente permitir el concepto de multitarea en una computadora o también de multiusuario.

## 00:25:16 – 00:30:16

Preguntas? Se entendió hasta ahora? Bueno. Entonces. Si bien el concepto dije que es un concepto complicado porque está de alguna forma vinculado con el paralelismo, con las cosas que suceden en el marco del tiempo en forma simultánea y temas de sincronización y eso es complejo de asimilar, el concepto de interrupción no se aleja del concepto cotidiano, de lo que cuando yo uso la palabra interrumpir. Esa palabra de uso cotidiano, voy a interrumpir una conversación, voy a interrumpir un trabajo, voy a interrumpir algo, no es muy distinto, de hecho es muy parecido al concepto de interrupciones en las computadoras.

Y entonces, Dada esa similitud entre el mundo cotidiano, el mundo de nuestra vida común y corriente, y la parte de computación, lo que hacen las computadoras, es que nosotros históricamente, llegado este momento, trabajamos, contamos en realidad una fábula. Y bueno, para que ustedes no sean la excepción, la generación que se quede sin el cuento, y como además estamos reeditando la versión para la posteridad grabada, vamos a contar también este año las andanzas de CPU Rodríguez. CPU Rodríguez es un personaje.

Primero, esto es una fábula, ¿no? ¿Se entiende? Es una ficción, es algo inventado. van a ver que hay unos detalles que claramente son inventados en el cuento este. C.P. Rodríguez es estudiante de arquitectura. Estudiante que, como ustedes, está estudiando arquitectura de computadoras. Es un estudiante aplicado, como ustedes. Bueno, supongamos que sí. En todo caso, dije que esto era una faula, ¿no?

O sea, que esto en realidad puede no ser tan así, ¿no? O sea, estamos exagerando un poquito. Y bueno, íbamos a imaginarnos que C. Pedro Rodríguez estaba preparando el examen de arquitectura de computadoras que tiene en breve, al día siguiente o el otro, y está en su casa, ya en la tardecita, concentrado estudiando arquitectura. Sí, dije dos palabras fundamentales, concentrado y estudiando. Y entonces, tiene el libro... Libros, una cosa de esas de papel que tiene letras impresas en color negro típicamente, que no sé si ustedes conocen o han manipulado alguna vez, pero bueno, es un dispositivo que se solía usar mucho antes.

Ahora no sé si me ha caído un poquito en desuso, pero en definitiva está con un libro estudiando para el examen de arquitectura. Y vamos a imaginarnos la siguiente situación. Está en la mesa estudiando. Y en ese momento suena el teléfono. ¿Qué hace ese Pedro Rodríguez? Tengan cuidado que van a responder. ¿Qué hace? Va a atender el teléfono. Me gusta la sinceridad. La franqueza es lo que me gusta.

Sí, va a atender el teléfono, estamos de acuerdo. ¿Pero qué hace antes? Si es un estudiante aplicado, sí. Exacto, se ve que el hombre es un estudiante aplicado, o lo interrumpen mucho. Bueno, si C.P. Rodríguez pretende continuar estudiando después de atender el teléfono, Obviamente necesita dejar marcado de alguna forma hasta dónde llegó. Y es más, diría. Ustedes piensan que Ezequiel Rodríguez viene y dice, las introducciones son un

## 00:30:16 – 00:35:19

mecanismo... Así, sale así. por lo menos termina de leer la frase. No es que te cae el teléfono y estás desesperado y salís así como bala para el teléfono. Lo que va a hacer C.P.U. Rodríguez, porque insisto, es un estudiante aplicado, va a terminar de leer la frase, va a marcar el lugar hasta donde llegó y ahí sí va a a iniciar el procedimiento de atender el teléfono, que consiste en ir hasta el teléfono. Estamos hablando también de esa especie en medio de esta indignidad de teléfono fijo, ¿no?

¿Está? Este, porque preciso que esté lejos de... Porque además, a ver, ustedes estudian con el celular apagado, ¿no? Imagino. Obvio. Me quedo tranquilo, me quedo tranquilo. Bien, entonces, el teléfono fijo, que además está medio lejos, ¿no?, Suena, va hasta el teléfono, levanta el tubo y dice, buenas tardes. Y ahí empieza ese protocolo, ese procedimiento de atención que consiste en intercambiar, a ver quién lo llama y todo lo demás. Supongamos que lo llamaba...

Por ejemplo, su novia, Memoria Fernández, la llamó justo, le dijo, lo siento mucho, Memoria, pero estoy estudiando para arquitectura. Imaginarás que no puedo salir, no puedo hacer nada, tengo el examen. El examen es difícil, se sabe. Y, bueno, termina de conversar, cuelga el teléfono y ¿qué hace? Vuelve, por supuesto, vuelve a la mesa de estudio y continúa estudiando a partir del punto donde había dejado marcado que había llegado. Y sigue por ahí. Perfecto. Entonces, repasemos. Ahí vimos un mecanismo de interrupción.

Hubo una solicitud de interrupción provocada por el teléfono un dispositivo físico que tenía algo para ser atendido, hizo algo para que C.P.U. Rodríguez le prestara atención. Y ahí C.P.U. Rodríguez terminó de leer la frase en cuestión, marcó donde había llegado, fue a atender, hizo una cierta rutina de atención, o sea, dialogó, Acordó o no determinada cosa, terminó, volvió a la mesa de estudio y continuó a partir del punto que había dejado. ¿Ok? Bien. Eso hasta ahí es un mecanismo de interrupción sencillo, y eso es lo normal.

Vamos a empezar a ponerle un poco de aditamento a nuestro ejemplo. Supongamos ahora que pasa lo mismo. Está Cepedro Rodríguez estudiando, suena el teléfono, termina de leer la frase, marca dónde está, va a atender el teléfono y cuando está atendiendo al teléfono suena el timbre de la puerta. ¿Qué hace Cepedro Rodríguez? Varias cosas. ¿Como cuáles?

Bien. El compañero dijo, puede cortar el teléfono e ir a tener la puerta o puede ignorar la puerta y continuar con el teléfono. Básicamente, ¿entendí bien? El compañero es un extremista, sin duda, porque el ejemplos a los extremos, digamos, puede convivir con ambos, José Luis Rodríguez, ¿no? Yo qué sé. Por ejemplo, supongamos que en el teléfono no está Memoria Fernández, no.

## 00:35:19 – 00:40:20

No está porque si no, me parece que lo que voy a decir no lo haría, pero está, le llamó la madre, le llamó la tía, no sé, la tía llamó, Tía, aguantá un minuto que me golpean la puerta, me tocan la puerta. La deja ahí, va a la puerta y realiza una rutina de atender a la persona que estaba en la puerta. Termina de atender, supongamos que fuera un cobrador, un acreedor vino a cobrar la factura, le pagó, cerró la puerta, volvió al teléfono, Continúa hablando con la tía y le dice, tía, mirá, te tengo que dejar porque tengo el examen, sé que. Cuelga y, por supuesto, ¿a dónde vuelve? A la mesa de estudio a continuar leyendo el libro desde donde había dejado. Eso es lo que ocurriría normalmente, pero lo que planteó el compañero no está equivocado porque sí perfectamente puede pasar así.

Por lo menos, la segunda opción que mencionó, que es, si la que llamó fue Memoria Fernández, ustedes saben muy bien que a la pareja es muy difícil decirle que aguanta que tengo que, no, no, habla conmigo y después hace lo que quiera. Y les aseguro que eso pasa a las parejas en cualquier etapa de la vida, en cualquier edad, eso no importa. Y entonces suena el timbre de la puerta y nada. Tiene mayor prioridad el teléfono y recién cuando termine de hablar por teléfono va a ir a atender la puerta.

Así que se acuerda. Pero en principio supongamos que ¿Se acuerda de que le queda una indicación ahí? Entonces, cuando termina la puerta de teléfono, va a atender la puerta. Cuando termina de atender la puerta, es ahí recién que vuelve a estudiar. Siempre vuelve a estudiar. Quédense con eso. Bien. Vamos a darle otra vuelta a esto. Vamos a ver este tema de la prioridad en otra situación. Supongamos de vuelta, está estudiando C.P.

Rodríguez y al mismo tiempo suena el teléfono y el timbre de la puerta. ¿Qué hace C.P. Rodríguez? Depende de la prioridad. Exactamente. Entonces, por ejemplo, si él sabe que lo está por llamar memoria y sabe que está por venir un cobrador, ¿qué va a hacer? Y va a atender el teléfono, obviamente. En cambio, si la que puede llamar es la tía y la que puede estar en la puerta es memoria, la prioridad va a ser otra y va a ir primero a la puerta y después, eventualmente, verá el teléfono.

Entonces la prioridad es algo que se aplica tanto cuando hay pedidos de interrupción simultáneos o lo que podríamos decir encadenados, o sea, un pedido de interrupción que aparece mientras estoy atendiendo otro pedido de interrupción anterior. Las prioridades se aplican en cualquiera de esos dos escenarios. Y de hecho, después vamos a ver esto que estamos ejemplificando con la anécdota de nuestro amigo Sepúlveda Rodríguez, ocurre, tiene un símil en el mecanismo de interrupción de las computadoras, donde va a existir un mecanismo de priorización que se va a aplicar tanto cuando ocurren pedidos simultáneos como cuando ocurre un pedido dentro de otro. y en función de la prioridad correspondiente, se va a obrar de una manera o de otra.

¿Ok? ¿Estamos entendiendo por dónde viene el asunto de las interrupciones? ¿Sí? Bueno, vamos a ver otra situación con nuestro personaje. Dijimos al principio

## 00:40:21 – 00:45:22

Que CPU Rodríguez era aplicado, muy estudioso, responsable. Casi ni parece estudiante de arquitectura, pero no importa. Es una fábula, créanme. Está desesperado porque le falta estudiar mucho, tiene poco tiempo y entonces dice, no puedo permitir que haya interrupciones, no me puedo interrumpir. Entonces, ¿qué hace? Y bueno, por ejemplo, se compró unos buenos auriculares de esos que te aíslan de todo, con una música medio New Age para no distraer demasiado, se calza los auriculares y que revienta el mundo.

Listo. Yo estudio, estudio, estudio, suena el timbre, el teléfono, todo eso, y... C.P.U. Rodríguez ignora olímpicamente todos los pedidos de interrupción porque no desea ser interrumpido por nadie con ningún agente externo ni la puerta ni el teléfono no quiere saber nada de nada con ser interrumpido y ese es el mecanismo queda sordo a los pedidos de interrupción. Habla bien. Capaz que está en una situación no tan extrema porque, a ver, bueno, sí, yo no quiero ser molestado, pero memoria me dijo que iba a venir, a pasar a saludarme y si yo no le doy la puerta voy a tener un lío brutal y no sé qué.

Y entonces dice, bueno, está. No voy a permitir que sea interrumpido por el teléfono, pero sí tengo que aceptar que sea interrumpido por el timbre de la puerta. ¿Cómo haría C.P.U. Rodríguez para lograr su objetivo? Ya si se caen esos calculares, no puede poner esos calculares porque eso lo deja sordo a todo. ¿Pero qué podría hacer? Silenciar el teléfono. O va y lo desconecta de una, o le baja la campanilla, o el mecanismo que el teléfono le permita. Digamos, apaga el teléfono y deja prendido el timbre de la puerta.

Si fuera al revés, si fuera que estabas prendiendo una llamada importante y un cobrador que iba a venir a cobrar, apagará el timbre y dejará encendido el teléfono para que pueda sonar. En ese caso, fíjense que... El bloqueo de los pedidos de interrupción es selectivo. Dejo que algunos me interrumpan y que otros no. Y lo hago actuando sobre el dispositivo. Actúo sobre el teléfono, actúo sobre el timbre. En el ejemplo anterior, estaba actuando sobre el CPU Rodríguez. Me ponía los auriculares y no escuchaba nada. O sea, son dos formas distintas de encarar, digamos, a qué tipo de solicitudes voy a atender.

Puedo no atender ninguna o puedo atender algunas. Para no atender ninguna, la forma más sencilla es actuar sobre CPU Rodríguez. Para hacerlo en forma selectiva, tengo que actuar sobre las fuentes de los pedidos de interrupción. En este ejemplo, el teléfono y el timbre de la puerta. ¿OK? Bien. Démosle una vuelta de tuerca más. Supongamos la siguiente situación. Si ya el tener un teléfono fijo de amigo extraño, lo que hay planteado ahora es todavía más extraño, pero bueno, sepan disculpar las licencias literarias de este cuento.

Supongamos que la casa de Cepedro Rodríguez tiene tres teléfonos, no uno, tres. Entonces, Cuando suena el teléfono, tenemos un problema adicional. O sea, hay una solicitud de interrupción que supongamos que Pedro Rodríguez está

## 00:45:22 – 00:50:23

dispuesto a atenderla, con lo cual va a terminar la frase que está leyendo, va a marcar hasta dónde llegó y se va a disponer a atender la solicitud de interrupción. ¿Qué dificultad adicional tengo ahora? ¿A cuál contesto? ¿A cuál teléfono atiendo? ¿Por qué eso no? Si están los tres juntos, en principio no tengo claro cuál es. Y se abren básicamente dos posibles maneras de darme cuenta. A ver si a alguien se les ocurre cuáles serían esas dos posibles maneras de darse cuenta.

¿Probas con todos? Sí. O poner un sonido distinto cada uno, pero por el compañero. O lo que es lo mismo, capaz que en vez de sonido distinto le pones una lamparita. Le pones algo del hardware del teléfono que te diga soy yo. El sonido distinto, el ringtone distinto, o una lamparita, o algo distinto. que se sacude, yo qué sé, no sé, algo que el hardware muestre de por sí mismo cuál es el que está solicitando la interrupción, cuál es el que está sonando, y entonces va a hacer proveedores y atiende solamente eso.

Pero si no tengo formas y son todos negros, horribles, igualitos, todos, y no tengo ninguna lamparita, ningún LED, ninguna cosa, ningún sonido especial, nada, son los tres igualitos y están todos juntos y el sonido sale así medio... imposible de identificar, tengo que hacer lo que planteó acá el compañero. Tengo que ir, atiendo el primero, hola, hola, no, este no era. Hola, hola, no, este tampoco. Hola, ah, sí, acá, ahí hay. Y ahí comienzo la atención de la solicitud. Pero tuve que hacer una etapa previa que fue identificar el dispositivo que había pedido la interrupción. En las computadoras pasa lo mismo.

Hay situaciones en las cuales tengo que identificar cuál es el dispositivo. Y las soluciones que hay también son estas dos. Una es que el hardware se identifique de alguna manera y la otra no hay más remedio que hacerlo por procedimiento, por software. Que es preguntarle a todos en un cierto orden o una cierta estrategia que eso después vamos a discutirlas, pero es la forma que tenemos de averiguar cuál fue el que hizo el pedido de instrucción. Y para ir terminando con la fábula de nuestro amigo, vamos a pensar en un caso concreto. de borde de esta situación de tener que identificar el dispositivo. Vamos a imaginarnos ahora que la casa de C.P.

Rodríguez tiene dos puertas, ¿no? Una puerta principal y una puerta de servicio. Y que, por supuesto, tiene botón del timbre en las dos puertas, ¿no? pero tiene un solo timbre, que yo puedo tocarlo, el botoncito del timbre está en cualquiera de las dos puertas. Primero vamos a pensar que el timbre que tiene las dos puertas en común, digamos, el timbre en común que tiene las dos puertas de la casa de Sepúlveda Rodríguez, es del tipo ese de, digamos, de...

de campanilla continua, esa que golpea una campanita, ¿no? Entonces, yo vengo, mientras me apoyen el timbre, el timbre suena. Supongamos que eso pasa también en la casa de Pedro Rodríguez. Y pensemos la siguiente situación. Viene Memoria Fernández a la puerta principal, toca timbre y desencadena, digamos, la situación en la cual

## 00:50:28 – 00:55:31

va a atender la puerta a C.P. Rodríguez. Supongamos que mientras está... Mientras está en esa condición atendiendo, viene alguien a la puerta de servicio, viene un cobrador a la puerta de servicio, toca timbre, y deja, además los cobradores son insistentes, se apoyó en el timbre y quedó así. Entonces, Sepúlveda Rodríguez termina de atender la puerta, y sabe que tiene que ir a atender la otra puerta porque sigue escuchando el timbre o escuchó un segundo timbre. Entonces, termina de atender a Memoria Fernández y luego va a atender la otra puerta.

Cuando termina de atender la otra puerta, recién ahí vuelve a estudiar. Bien. Supongamos ahora que el timbre que tiene la casa de C. Pedro Rodríguez no es de esos timbres de campanilla continua, sino que son estos timbres más modernos, que son tipo gong, y que cuando uno aprieta hace gong y ta. Y si vos te quedás así, hizo gong una vez y listo. Supongamos que esta vuelta en realidad vinieron dos acreedores. Esta persona, Sepúlveda Rodríguez, tenía algunas deudas. Se ve que había comprado muchos libros para estudiar arquitectura y quedó con algunos pendientes ahí. Y entonces aparece el cobrador en la primera puerta y como buen cobrador hizo así y se quedó esperando que llegara Sepúlveda Rodríguez a abrir.

Sonó gong, lo escuchó Sepúlveda Rodríguez. Y entonces comenzó la secuencia de terminar la frase, marcar dónde va, ir hasta la puerta. Estando en eso, en la otra puerta llegó un segundo cobrador e hizo lo mismo. Se puso así contra el botón. ¿Sonó? No, porque el otro señor tenía apretado todavía, porque Ezequiel Rodríguez no había llegado a pretenderlo todavía. Entonces, Ezequiel Rodríguez llega a la puerta número uno, la abre, atiende, paga con toda tristeza, paga su cuenta, cierra la puerta y ¿qué hace? Ajustear.

¿Y en la puerta dos qué hay? Un cobrador así. Ustedes saben que los cobradores son bastante insistentes, ¿no? O sea, perseverantes. Está así. Y ahí justo llega Memoria Fernández a la puerta uno. ¿Qué pasa? No va a sonar. Por lo tanto, se podría decir que va a tener dos problemas. Va a tener una deuda que se le va a inflar y va a tener un lío con la novia de aquellos. No me atendiste la puerta, te fui a saludar y decirte suerte para mañana y no me atendiste.

Situación dramática para Cepedro Rodríguez. Y eso también pasa en las computadoras. Es un poquito distinto este ejemplo de lo que ocurre realmente en el mecanismo de Harvard, pero después vamos a ver que algo pasa muy parecido. Y aquí estamos. ¿Qué tendría que haber hecho Ezequiel Rodríguez sabiendo antemano que tiene ese timbre falluto? ¿Qué? Ah, está bien, vos a los cobradores tenés cortito, ya veo que... Claro. Y toquen buenas veces. No, pero los cobradores, viste, son gente pesada.

Se pone así hasta que no me atiendan, no me voy. Chequear las dos puertas. ¿No? Entonces, se produce que es vivo, sabe que tiene ese lío, terminó con la primera puerta, va a la segunda, atiende, todo bien, cierra la segunda puerta y se va feliz a estudiar. Se va feliz. ¿Qué pasó mientras iba caminando de la puerta 1 a la puerta 2 si llegó a la puerta 1 un nuevo cobrador? Porque este tipo tiene mucha deuda, ¿saben? Yo estoy pensando que en realidad son deuda de otro tipo, pero no importa.

## 00:55:31 – 01:00:29

Así, en la puerta 1. ¿Qué hacemos? Y bueno, vamos a la puerta 1. Atiendo a la puerta 1. Y ahora sí, me voy a estudiar tranquilo. No. No puedo. Bien. No se angustien. Hay solución. Todo se puede resolver. Pero no vamos a espoliar, porque es algo que van a hacer, se va a mantener en práctico, resolver el problema este.

Así que no voy a decir cómo es la solución, para que ustedes puedan pensarla por sus propios medios. Bien, ¿se entendió esto? ¿Se entendió todas las situaciones por las cuales pasó nuestro personaje? ¿Se entiende? A ver, lo que vamos a hacer a partir de ahora, con interrupciones, es tratar de darle un poco más de formalidad a esto, pero en definitiva más o menos ya dijimos todo lo que hay que saber de interrupciones. De esto se trata. Se trata de un mecanismo por el cual el hardware avisa a la CPU que tiene algo que tiene que ser atendido por la CPU y la CPU dispara un mecanismo que le permite justamente realizar rutinas de atención a esas solicitudes por parte del hardware y que tienen ciertas reglas, que tienen sistemas de prioridad, que tienen mecanismos para identificar quién es el que está pidiendo y que en definitiva constituye un mecanismo completo para procesar solicitudes externas a la CPU.

Pedidos que vienen de afuera de la CPU. A partir de ahora vamos a tratar de formalizar un poco esto, pero van a ver que vamos a identificar siempre claramente la parte del cuentito que corresponde a la parte, digamos, de la vida informática real. Entonces, vamos a empezar por la definición. Vamos a tratar de dar un par de definiciones. Definición de qué es una interrupción. Una interrupción o el mecanismo de interrupción es un mecanismo por el cual ocurre una alteración del orden lógico de ejecución de instrucciones, que es provocada, esa alteración es provocada por un evento externo, en forma asincrónica a la ejecución del programa y por fuera del control de éste.

La definición tiene los siguientes elementos. Alteración del orden lógico de ejecutar instrucciones. Esto, la similitud con el ejemplo que vimos es, no sigo leyendo, el libro es el programa. La siguiente sentencia que voy a leer no es la que viene a continuación en el libro, sino va a ser lo que yo digo en la puerta, en el teléfono, lo que sea. Voy a pasar a ejecutar otras rutinas distintas de estudiar. Entonces, es una alteración de ese orden lógico, llamamos orden lógico, porque incluye los saltos que eventualmente haya en el programa. O sea, nosotros habitualmente decimos que la próxima instrucción a ser ejecutada es la que está a continuación en la memoria, pero ¿se acuerdan que si tengo un salto, eso no es tan así?

Bueno, orden lógico es incluyendo los saltos de acuerdo a la lógica del programa.

## 01:00:33 – 01:05:36

Es provocado por un agente externo. O sea, no es algo que la CPU lo haga por sí mismo. O sea, no es el programa que lo hace. No es un salto, no es una instrucción de call, no es una instrucción de jump. Es un salto, sí, porque se pasa a ejecutar otra cosa, pero lo provoca un agente externo. Típicamente estamos hablando de la entrada-salida. Dispositivos de entrada-salida, controlados de entrada-salida, son los que típicamente generan ese evento externo. Y decimos que es asincrónico con la ejecución del programa. ¿Esto qué quiere decir?

Que en principio, esta alteración del orden de ejecución puede suceder en cualquier momento. O sea, no está definido en qué parte del libro va a sonar el teléfono. o va a sonar el timbre de la puerta. Puede ser en cualquier momento. Y finalmente, fuera del control del programa. Quiere decir que después vamos a ver que en realidad el programa tiene cierto grado de control, pero no puede determinar el momento en que ocurre. Puede establecer un cierto marco, pero el momento exacto no determina el programa. O sea, el programa no puede hacer nada en principio para que eso ocurra o deje de ocurrir.

En realidad sí puede hacer que tiene que ver con el ejemplo que vimos de ponerse auriculares y ese tipo de cosas que tiene un correlato en el mundo de las instrucciones. Pero en principio a lo que voy es Ese evento externo provoca una alteración al programa y el programa no puede hacer nada para evitarlo, básicamente. O para determinar en qué momento ocurre. Esas son las definiciones. Otra posible definición sería algo así como Podríamos decir que el mecanismo de interrupciones es un mecanismo por el cual se logra la ejecución de una rutina de software bajo el control del hardware de entrada-salida.

O sea, que en el momento en que el hardware de entrada-salida lo necesita, logra que se ejecute una pieza de código asociada a ese hardware de entrada-salida. Esa es otra definición posible del mecanismo de interrupciones. La primera que vimos capaz que es un poco más genérica. La segunda está más focalizada en la rutina de atención a la interrupción, que es efectivamente una pieza de código. Es el equivalente a lo que yo hablo en la puerta o lo que yo hablo por teléfono. Que es el pedazo de programa, el pedazo de código que dialoga específicamente con el dispositivo que solicitó la introducción.

¿Se entendió? ¿Sí? Bueno. Bien. Bien. Bueno, comencemos entonces ahora a repasar los distintos elementos del mecanismo de interrupción usados en las computadoras. ¿Cómo se implementa esta definición que hemos dado? Y entonces comencemos por decir, por hablar de lo que es el pedido de interrupción. El pedido de interrupción es el mecanismo por el cual los controladores de entrada y salida le avisan a la CPU que necesitan ser atendidos, o sea, realizan el pedido.

Típicamente eso se hace con una señal que el controlador de entrada-salida genera y que, luego vamos a ver, de alguna forma le llega a la CPU. La CPU tiene una entrada, una o más de una entrada de pedidos de interrupción y los

## 01:05:36 – 01:10:42

controladores de entrada-salida tienen una salida de pedido de interrupción. Esa salida de pedido de interrupción típicamente se activa cuando se dan determinadas condiciones por las cuales el controlador requiere ser atendido. Por ejemplo, supongamos un controlador de comunicaciones que va a intercambiar información con otra computadora. Por ejemplo, necesita ser atendido, por lo tanto genera un pedido de interrupción cuando le llega un nuevo mensaje, por ejemplo, un nuevo carácter. Supongamos que es un controlador de Abyte. Le llega un nuevo carácter, pide interrupción para que la CPU esté enterado que llegó un nuevo carácter.

Ese mismo controlador, por ejemplo, cuando la CPU le escribe un carácter para transmitir, cuando termina de transmitirlo, genera un pedido de interrupción para avisarle a la CPU, terminé de transmitir lo que me pediste. Un controlador de teclado, por ejemplo, solicita un pedido de interrupción, solicita una interrupción cuando detecta que alguien aprieta una tecla. Y típicamente los controladores de teclado también piden interrupción cuando detectan que soltamos la tecla. Entonces, puede haber múltiples motivos por los cuales un controlador de entrada a salida va a solicitar interrupción.

Pero típicamente, todas esas pedidas de interrupción se canalizan por la misma señal eléctrica, por la misma línea, digamos, que se va en el bus de control, típicamente, que sale Esa señal que sale del controlador de entrada y salida y entra a la CPU. Por ahora pongamos que entra a la CPU. ¿Ok? Normalmente, la señal de pedido de interrupción generada por el controlador de entrada y salida va a estar en 1, va a estar en alto, va a estar en activo, hasta tanto... ocurra alguna situación por la cual el controlador de entrada-salida entienda que fue atendido.

El entender que fue atendido, eso depende del controlador. Por ejemplo, hay controladores que se dan por atendidos, pongamos el caso de vuelta del controlador de comunicación en serie, Hay controladores que se dan por atendido cuando se les lee el registro de estado. Típicamente en el registro de estado de un controlador de entrada y salida hay una copia del valor de esa salida. El pedido de interrupción es un bit también del registro de estado. Entonces, cuando yo leo el registro de estado, se da por satisfecho y apaga, baja a cero el pedido de interrupción. Hay controladores que, por ejemplo, si la interrupción la pidieron porque recibieron un carácter, recién dan por atendido el pedido cuando es leído el registro de datos de entrada.

No alcanza con leer el registro de estado. Tengo que leer el registro de entrada de datos y ahí recién el controlador baja el pedido de interrupción. Hay controladores que... requiere la escritura en un registro especial para apagar el bit de pedido de interrupción, o sea, la señal de pedido de interrupción. Entonces, los controladores de entrada y salida que tienen manejo de interrupción normalmente levantan el pedido, ponen a uno su salida de pedido Y ese 1 permanece ahí en el tiempo hasta que pase algo, o sea, hasta que la CPU haga algo. En definitiva, el programa que está corriendo la CPU, o sea, esa pieza de código que va a atender al dispositivo haga algo específico que normalmente está en la hoja de datos de la especificación técnica del controlador que dice, bueno, yo para...

darme por atendido para bajar el pedido de interrupción, tiene que suceder esto, o

## 01:10:42 – 01:15:43

esto, o aquello. Y si el programa, si la rutina de atención no hace eso, él sigue con la manito levantada pidiendo interrupción. Bien. Eso es en materia de pedido de interrupción. Eso es equivalente al timbre de la puerta, a la campanilla del teléfono. El teléfono es el control de entrada y salida y la campanilla es el pedido. El teléfono sigue sonando hasta que lo atiendas, básicamente. Bueno, en realidad el teléfono fijo tiene un cierto periodo, si atendiste ante él te corta por sí mismo, pero bueno. El timbre no, especialmente si es un acreedor, ese funciona hasta que atiendas.

Vamos a ver ahora la detección del pedido. La detección es lo que hace en principio la CPU. Después vamos a ver que hay alguna otra alternativa. Pero por ahora pensemos que es una entrada de la CPU a la cual yo conecto los pedidos de interrupción que salen de los controles de entrada y salida. Y las CPUs tienen dos variantes del mecanismo de detección. Pueden detectar por nivel o por flanco. Se llama detección por nivel cuando la forma de saber si hay un pedido de introducción pendiente es fijarse el estado actual de esa entrada.

Si el estado actual de esa entrada es 1, la CPU dice hay un pedido de interrupción pendiente. Eso es detección por nivel. La detección por flanco dice que hay un pedido de interrupción si ocurre una transición de 0 a 1 en la entrada de pedido de interrupción. O sea, lo que importa no es el estado actual, sino lo que importa es que existió la transición. Esta es la parte que es distinto el ejemplo de la vida cotidiana con la realidad informática. Por ejemplo, dijimos que el que hacía eso era el timbre. Y en realidad, el timbre es el que pide.

En los sistemas de computación, el pedido siempre es por nivel. Los controles de entrada y salida trabajan siempre por nivel. Dejan arriba la salida hasta que alguien los atienda. Lo que es por nivel, como el timbre de campanilla continua, o por flanco, como el timbre de campana, Es la detección. Esa es la única diferencia que hay entre el ejemplo como la vida misma y lo que sucede en la práctica de las computadoras. Acá lo que es distinto es la detección, por nivel o por flanco. Pero tiene exactamente el mismo problema que describimos en el ejemplo.

¿No? Dado que, en definitiva, todas las salidas, los controles de entrada y salida, terminan siendo un OR cableado colocado a la entrada del pedido de interrupción, que suele ser una sola. Vamos a ver después que hay otras alternativas, pero pensemos en una sola. Si tengo múltiples controles de entrada y salida, voy a tener un OR cableado a esa entrada. Si esa entrada es por flanco, ¿qué sucede Si un controlador pidió interrupción y mientras no fue atendido, otro controlador pidió interrupción. La primer pedido de interrupción hizo mover de 0 a 1 la entrada de interrupción.

Con lo cual, si lo miramos... Acá vino el primer pedido y esto hizo que esta subiera. Hubiera un flanco. Pero acá apareció otro pedido y

## 01:15:44 – 01:20:43

como este todavía no había bajado, este en realidad, este fue el 1, este es el 2 y esta es la entrada. Esta es la entrada del pedido de interrupción. Esta transición de 0 a 1 provocó una transición de 0 a 1 en la entrada de la CPU. Acá la CPU entendió que había un pedido. Pero mientras fue a atenderlo y logró que este señor bajara su pedido de interrupción, este señor subió.

Como es un orcableado, acá hay un 0 ahora, pero acá sigue habiendo un 1. Con lo cual aquí sigue habiendo un 1. este flanco que está aquí del controlador 2 la CPU no lo vio y lo que es peor no lo vio y como no lo vio no atendió al controlador 2 el controlador 2 nunca va a bajar su pedido de interrupción y por lo tanto el mecanismo de interrupción quedó bloqueado y no tiene más porque si el controlador 1 vuelve a interrumpir ahora tampoco se entera nadie o sea Lo que contamos en el ejemplo con las campanas de GON pasa acá.

No por la forma en que se genera, sino por la forma en que se detecta el PIB de interrupción. Sí. Sí. No, justamente como acá el compañero pregunta si como es un OR cableado no habría un cortocircuito cuando prenden dos. No, en realidad. El potencial cortocircuito es cuando uno estuviera en 0 y el otro estuviera en 1. Pero el error cableado justamente resuelve eso. El error cableado te permite unir salidas porque en realidad solamente van a estar activas las que están en 1. Las demás están flotantes, o sea, las que quieren ser están en 1.

Entonces funciona como error cableado por ese motivo. La implementación de ese orcableado es un poquito distinta de la implementación que vimos, pero conceptualmente hace lo mismo. O sea, no se quema nada, no te preocupes. ¿Ok? Bueno. Sigamos. Vamos a ver ahora el mecanismo de atención. ¿Qué sucede en la CPU cuando se detecta un pedido de interrupción?

Y vamos a hacer el caso normal, digamos, que está todo bien. No, CPU Rodríguez no tiene los auriculares, está el teléfono prendido, el timbre prendido, todo para atender. Entonces, cuando llega el pedido de interrupción, la CPU hace el equivalente de lo que nuestro amigo CPU Rodríguez hacía al terminar de leer la frase en la cual estaba. ¿Qué traducción puede tener esa acción? Sí, termina de ejecutar la instrucción en curso. Termina instrucción en curso.

Esto en realidad es la consecuencia de lo que en realidad pasa. Lo que en realidad pasa es que el pedido de interrupción, la existencia de un pedido de interrupción, se chequea al final del ciclo de instrucción. Antes de empezar un nuevo fetch, se chequea en la etapa final, ya sea el execute o el write o el que corresponde a la etapa final del ciclo de instrucción. Lo que se ve de afuera, es que sin importar dónde caiga el pedido de interrupción, la instrucción se termina. Y el efecto es, no quedan instrucciones por medio camino, o sea, se termina completamente.

Se guarda el resultado, donde corresponda, todo termina bien.

## 01:20:45 – 01:25:42

Y ahí comienza el mecanismo de atender el pedido. Y al igual que nuestro personaje marcaba hasta dónde había llegado, ¿con cuál objetivo? Con el objetivo de volver y continuar desde ese punto. Aquí se salva la dirección... de la próxima instrucción.

Y cuando hablo de salvar la dirección de la próxima instrucción, es la próxima instrucción que iba a ser ejecutada. Eso incluye que si fue un salto lo último que ejecutó, la dirección es hacia donde iba. O sea, típicamente va a ser la que está a continuación de la memoria, pero si es un salto y es un salto que se haya ejecutado, en caso que sea condicional, va a ser a donde tenía que ir. ¿Ok? El siguiente paso de este mecanismo consiste en identificar... el dispositivo por hardware o sea en el caso que el mecanismo sea por hardware voy a identificar el dispositivo en definitiva obtener la identificación Después vamos a explayarnos en cómo se hace esta identificación por hardware.

Por ahora, estamos de una forma enumerando los pasos que se dan para atender un pedido de interrupción. Una vez que tengo identificado el dispositivo o en su defecto identificada la entrada del pedido de interrupción en forma general, Si no tengo forma de identificar por hardware, lo va a hacer el software. Pero ahí sí, en ese caso usaré la identificación de la entrada de pedido de introducción. Tengo que obtener la dirección de la rutina. Obtiene dirección de la rutina.

de atención a la interrupción. Las siglas en inglés que típicamente se usan son ISR, que significa Interrupt Service Routine, rutina de servicio de la interrupción. Se puede hablar de rutina de atención, rutina de servicio, es lo mismo. La sigla más usada en inglés es ISR. Nosotros muchas veces le hablamos de rutina de atención a la interrupción. Eso obtiene la dirección. Que la dirección está asociada a la identificación del dispositivo. Si no tengo una identificación del dispositivo, será la dirección de la rutina genérica de pedidos de interrupción. Pero siempre tengo una dirección de una rutina que va a procesar el pedido de interrupción.

A continuación, lo que hace CPU es enmascarar las interrupciones. La palabra enmascarar o enmascara, aquí equivale a deshabilitar. O sea, lo que está haciendo es deshabilitar las interrupciones, deshabilitar los pedidos. Es el equivalente de ponerse los auriculares. ¿Por qué se habla de enmascarar?

## 01:25:46 – 01:30:48

Bueno, el mecanismo equivalente de los auriculares de C. Pedro Rodríguez en las CPUs, físicas, digamos, consiste en que hay un bit en el registro de estado del procesador que es el bit que indica si las interrupciones están habilitadas para la CPU. Y en realidad lo que hace en el paso de detección, este, Si quieren, más bien acá, cuando chequea el pedido de interrupción, no chequea el estado de la entrada o del flanco. Chequea el AND de eso con el bit que está en el registro de estado.

Si ese bit está en 1, el AND da lo que dé la detección. Pero si ese bit está en 0, Por más que haya un pedido de interrupción, el AND va a dar cero y entonces a los efectos de la CPU no hay pedido de interrupción ninguno. Este es el equivalente de los auriculares. ¿Por qué? Porque bloquea todo pedido de interrupción. No escucha a nadie. Bien. Lo que hace la CPU durante el proceso de desencadenar la atención de la interrupción, uno de los pasos es justamente poner en cero ese bit.

Y con eso logra que no se acepten más interrupciones. Ahora vamos a volver porque vamos a explicar por qué hace eso. Y el último paso es saltar a la rutina de atención. Vamos a profundizar un poco más por qué mascara las interrupciones, por qué hace eso. La razón es la siguiente. En realidad, hay un punto muy importante en todo esto, que es la propia definición que dimos de mecanismo de interrupciones.

El programa que es interrumpido no sabe que fue interrumpido. No tiene forma de controlarlo. Él estaba ejecutando feliz y contento, le sacaban la CPU y pasaban a ejecutar otro código. La rutina de atención. Entonces hay un problema ahí, que es el contexto del programa interrumpido. ¿Qué se le llama el contexto del programa? El contexto del programa es el valor que tienen todas sus variables. Todos los resultados intermedios que almacenó la memoria, todos, eso es el contexto del programa. E incluye todos los valores que almacenan los registros de la CPU.

Que a todos los efectos son variables. Pueden ser variables temporales, transitorias. Que muchas veces ni siquiera el programador es consciente de eso, el de alto nivel, porque lo hace el compilador eso. Pero cuando nosotros hacemos programación de bajo nivel tenemos que tener cuidado porque ese contexto es contexto del programa interrumpido. La rutina de atención a la interrupción es una pieza de código, es un software. Para ejecutar seguramente va a precisar registros. Guardar cosas temporales en registros. hacer cuentas intermedias, yo qué sé, no sé cuántas cosas va a tener que hacer.

## 01:30:50 – 01:35:52

No más, para leer el registro de estado del controlador, precisa el registro AX o el registro AL, porque la instrucción IN no usa otro. No tengo otra forma de leer la entrada-salida. Por lo tanto, yo necesito que el contexto ese sea preservado. Hay una parte del contexto que el software no puede salvar por sí mismo y es la única parte del contexto que por lo menos el procesador Intel, Intel hace una más, una de más, pero en general los procesadores solamente salvan un pedacito del contexto muy particular, que es la única parte que no puede salvar el software de la rutina de atención. ¿Cuál es ese contexto que no puede salvar?

La FLAX, bueno, el compañero dice la FLAX. Es cierto que Intel salva la FLAX. Pero, por ejemplo, el profesor de Rigno lo hace. Y funciona. No es necesario. Es cómodo. Pero no es estrictamente necesario. ¿Cuál es lo que sí es estrictamente necesario que haga el hardware? El puntero de instrucción. O sea, esto que puse como el paso 2. La dirección de la posición de instrucción. Esto es el programa que va a ser llamado para atender la pedida de introducción.

No tiene ni idea de dónde está. No tiene forma de saberlo. Si no lo hace el hardware, no lo hace nadie. Pero el resto de los registros, incluyendo el registro de banderas, el registro de estado del procesador, lo podría llegar a hacer la rutina de atención. En el caso de Intel, lo hace el hardware. pero en otros casos no. Entonces, la primera actividad que va a tener que tener la rutina de atención a la interrupción, ¿cuál va a ser? Va a tener que, de alguna manera, salvar el contexto que implica salvar los registros que va a precisar usar para poder ejecutar. Ahí, por ejemplo, Intel tiene la ventaja para el programador de brindarnos un stack, donde se hace bastante fácil hacer eso.

Los profesores Riggs no tienen stack, pero terminamos implementando un stack por software para poder hacerlo y terminamos en la misma. Lo más cómodo. Ahora bien, dijimos que es la primera actividad que tiene que hacer la rutina de atención e interrupción. ¿Qué pasaría si cuando voy a empezar a ejecutar la primera instrucción viene otra interrupción? Supongamos la mayor prioridad, por ahora, aunque todavía no discutimos las prioridades. Pasaría al mismo mecanismo y pasaría a ejecutarse la rutina de la segunda que interrumpió.

Y estaría salvando el contexto del programa principal sin que necesariamente haya usado el contexto del anterior, con lo cual se puede generar fácilmente un lío de que quede el contexto destruido. Si yo no le doy tiempo a la primera rutina de atención a que logre salvar el contexto del problema principal y establezca su contexto para que luego sea salvado por eventualmente una segunda interrupción que venga a continuación, yo puedo llegar a tener problemas con la consistencia del contexto. Para evitar eso, el mecanismo de hardware deshabilita las interrupciones y entonces la rutina de atención se comienza siempre a ejecutar con las instrucciones deshabilitadas.

Y salvo que yo expresamente deshabilite, van a estar deshabilitadas. ¿Ok? Eso me va a permitir garantizar de que yo voy a poder salvar todo el contexto que precise y recién ahí, si quiero, habilito las interrupciones para que me interrumpa otro. Esa es la razón por la cual los procesadores deshabilitan las interrupciones antes de invocar a la rutina de atención. Por una razón muy similar a esa, los procesadores arrancan cuando uno se

## 01:35:52 – 01:40:49

enciende, arrancan siempre con las interrupciones enmascaradas. O sea, no aceptan interrupciones. Y si uno no las habilita, no andan directamente. Bien. ¿Hasta aquí se entendió más o menos? ¿Sí? ¿Preguntas? Sí. Sí, el problema tenés es que, suponete, para hacerla peor, suponete que la interrupción es de sí mismo, se interrumpe de vuelta el mismo, ¿no? Tenés una instancia que salva el contexto del programa principal y después vos usas una instancia anterior, ¿no?

Por ejemplo. Entonces, eso te puede generar algún problema por la secuencia, porque vos en realidad No vas a haber atendido la primera interrupción y vas a estar atendiendo la segunda interrupción del mismo evento. Ponele. Porque no hay, digamos, vos no sabes en principio cuál interrupción te viene. Supongamos que tenés un control en trasera que viene ráfaga, ¿no? Te manda todo junto rapidito. Si vos no, digamos, aceptás la interrupción de una manera u otra, vas capaz que hay que dar vuelta la secuencia porque perdés el contexto de la instancia.

Cosas por el estilo pueden pasar. Entonces, para prevenir todo ese tipo de cosas, lo dejan en manos del programador. No es que lo prohíban. Vos podés habilitar las introducciones, pero ya controlando en qué momento lo hacés y si querés hacerlo. Esto hay que tener mucho cuidado, especialmente En los sistemas, en programas, o sea, en ambientes donde yo tenga rutinas de interrupción variadas, tengo que tener mucho cuidado de que no me quedarme en una rutina de atención de interrupción esperando por un evento que corresponde a otra rutina de interrupción.

Por ejemplo, yo digo, tengo que esperar, digamos, no sé, supongamos, pongo un ejemplo. Si me llega un cierto carácter por un controlador de serie de comunicaciones, tengo que esperar un carácter nuevo hasta 10 milisegundos y si no, doy error. Y yo dije, ah, está bien, cuando me llega el primer carácter me quedo esperando en la rutina de atención a que llegue el segundo y cuento 10 milisegundos con un contador de tiempo que tenga una tercera interrupción. Bueno, si yo no habilite esas interrupciones, nunca voy a contar el tiempo.

Con lo cual, voy a quedar eternamente allí. Entonces, hay que tener algún cuidado y, sinceramente, para el nivel que pretendemos que ustedes adquieren en este curso, les sugiero no usar rutinas de atención que tienen que ser interrumpidas por otras rutinas de atención. O sea, evitar ese tipo de lógicas porque son bastante complicadas. Muchas veces son muy elegantes porque a veces se puede resolver muy fácil un problema, pero hay que saber hacerlo. Es medio complicadito. Bien, ¿más preguntas?

Bueno, vamos a profundizar ahora En lo que habíamos comentado de la identificación por hardware. O mejor dicho, vamos a empezar por la identificación del dispositivo. Y el primer caso que vamos a ver es por hardware. Para identificar el dispositivo que interrumpe por hardware hay distintas alternativas, varias. Una podría ser, por ejemplo, múltiples líneas de entrada de pedido.

## 01:40:56 – 01:45:59

Por ejemplo, la CPU tiene ocho entradas de pedido de interrupción. Entonces yo tengo cinco controladores, conecto el primer controlador a la entrada uno, el otro a la entrada dos, a la entrada tres, cuatro y cinco. Listo. Si el pedido de interrupción viene por la entrada dos, ya sé que fue el controlador número dos. Si viene por la entrada cuatro, fue el cuarto. ¿No? Entonces, la forma de saber qué controlador me interrumpe es saber por cuál entrada vino el pedido de interrupción.

Eso es una manera. A su vez, esto tiene dos variantes, se podría decir. Una variante que es líneas independientes. El ejemplo que puse, tengo ocho entradas separadas. O podría ser líneas codificadas. En una época era muy común tratar de ahorrar patitas de los integrados porque había una dificultad mecánica en construir los integrados con muchas patitas. Hoy eso ya está más que superado.

Pero este tipo de cosas se vio bastante a los principios de la era de los microprocesadores. Por ejemplo, para tener 16 entradas distintas de pedido de interrupción, para atender hasta 16 controladores distintos, en vez de usar 16 líneas de entrada separadas, patitas en definitiva del integrado separadas, uso 4 y pongo un codificador externo que codifique el de 16 en 4 bits. Entonces, lo que me presenta es el número de la línea real que está pidiendo, me la presenta codificada en la CPU y de esa manera me ahorro patitas el integrado de la CPU. Claro, a costa de poner un codificador externo.

Bueno, por definitiva, todo se puede. Actualmente ese problema, como digo, está superado y si todavía se usa ese tipo de cosas es por razones de compatibilidad o por razones que tienen que ver con la historia. Más que por la necesidad de ahorrarnos algunas patitas. Bien. Esto es en múltiples líneas. Después, el siguiente mecanismo que vamos a ver, tengo un borrador, lo diseñó Intent. para sus primeros microprocesadores de 8 bits y 16 bits, que es el mecanismo INT-INT-A.

El mecanismo INT-INT-A funciona así. Tenemos acá la CPU Intel Tengo acá la memoria. Y supongamos que acá tengo dos controladores de entrada a salida. Esto, como ya sabemos, está conectado por los buses de dirección, de datos y de control. y los controladores de entrada salida tienen la salida INT que van a la entrada INT de la CPU. Y esto que está acá es en realidad un OR cableado, no sea... Vamos a dejarlo distinto para que quede mejor.

Esto de acá va por el bus con un OR cableado. Estas son las salidas del pedido de interrupción, van con un OR cableado a la entrada del pedido de interrupción de la CPU y la CPU tiene una salida llamada INT A que va

## 01:46:00 – 01:51:02

al primer controlador y el controlador a su vez tiene una salida de Int A que va al segundo controlador. Cada controlador tiene una entrada de Int A y una salida de Int A. Y la conexión del Int A es encascada. Sale el Int A de la CPU, va a la entrada del primer controlador, de la salida de Int A del primer controlador va a la entrada del segundo, de la salida del segundo va a la entrada del tercero y así sucesivamente. Ok, entonces. ¿Qué hace la CPU Intel x86 cuando le llega un pedido de interrupción, cuando detecta un pedido de interrupción en su entrada INT? Bueno, hace lo que termina de ejecutar la instrucción.

Y pasa, identifica o salva la dirección IP y todo lo demás. Y pasa ahora a identificar el controlador de entrada y salida que pidió interrupción. Y como lo hace, pone su salida int a en 1. Activa int a. Y el mecanismo es tal que si este controlador no está pidiendo interrupción, debe copiar el valor 1 de la entrada en la salida. y lo mismo deben hacer todos los controladores que no están pidiendo interrupción. Pero aquel controlador que sí está pidiendo interrupción, supongamos que este dibujo es el primero, debe cortar la propagación del int a hacia los demás para ser él solo el que va a contestar y en ese momento colocar en el bus de datos Su identificador.

Un identificador que en el caso de Intel lo propuso de 8 bits. Se lo coloca en la parte, si el bus de datos tiene más de 8 bits, lo pone en la parte baja del bus de datos, en los 8 bits menos significativos, al momento de recibir el IND A. La CPU hace un ciclo de lectura, como si estuviera leyendo de entrada a salida, y obtiene ese ID A. colocado en el bus por el controlador entrada-salida. SID es el que va a permitir acceder a la dirección de la rutina de interrupción correspondiente a ese controlador que en el caso de Intel, en el caso de x86, así como otras arquitecturas, lo hace a través del llamado vector de interrupciones.

El vector de interrupciones es un arreglo que está en el primer kilobyte de la memoria del 8086 que tiene 256 posiciones. Cada posición corresponden a dos palabras y esas dos palabras son el puntero FAR a la rutina de introducción. Quiere decir puntero FAR significa nuevo valor del Code Segment, nuevo valor del Instruction Pointer. Se acuerdan que los punteros FAR en Intel, están constituidos por dos palabras de 16 bits, segmento y desplazamiento. Bueno, aquí dan el valor del segmento de código nuevo y el valor del desplazamiento nuevo, donde está la rutina de atención a la interrupción.

Y el ID no es nada más ni nada menos que el índice de ese vector. Por ejemplo, si el ID es 8, va a ir al vector de interrupciones de 8 y va a traer el nuevo valor del CS y el nuevo valor del IP. Bien, este mecanismo fantástico. Intel dijo con esto la rompo. Bueno, lamentablemente para Intel no fue así. Porque pasó dos cosas. Primero lo que pasó fue que en el momento en que Intel propone este mecanismo con su microprocesador de 8 bits, el 8080. Yo creo que ya se los comenté, pero en ese momento Intel no era el líder del mercado

## 01:51:02 – 01:56:00

de los microprocesadores. El líder del mercado de los microprocesadores de 8 bits era Motorola. Y Motorola no tenía un mecanismo así. O sea, los controladores de entrada y salida de Motorola no ponían ningún identificador en ningún lado. No tenían entrada de Inta, tampoco salida de Inta. Sí tenían salida de pedido de introducción, pero no tenían un mecanismo de este tipo. ¿Y qué pasó? Que el mercado de controladores de entrada y salida para Motorola era mucho más grande que el que pudo armar Intel, que armó tres o cuatro... controladores que hacían esto, pero la industria no lo siguió.

Porque además hay otro detalle, que es, tengo solamente 256 identificadores posibles, pero por ejemplo, el controlador, no sé, de... de puerto Ethernet del fabricante A es distinto del controlador de Ethernet del fabricante B y por lo tanto el software que tiene que correr es distinto. Y para que este procedimiento, este mecanismo fuera puro, deberían tener IDs distintos. Y claramente, si yo voy a considerar ID distintos los múltiples fabricantes de controles que pueda haber, 256 valores no me alcanza.

Entonces, como que no era un mecanismo que fuera muy eficiente, por decirlo así. El problema fue que no tenía mercado, porque Motorola era el líder y pautaba todo. Entonces, La gente que quería construir computadoras alrededor del procesador Intel quería usar los controladores que usaba Motorola. O que estaban diseñados para trabajar con Motorola. O sea, que estaban diseñados para no tener Int-A. De hecho, para no tener Int-A, entrada y salida. ¿Cómo resolvió Intel eso? Bueno.

Ya que no puedes con ellos, únete. creo un controlador de interrupción. El controlador de interrupciones es un controlador de entrada-salida que maneja pedidos de interrupción. Como controlador de entrada-salida respeta el mecanismo INT-A de Intel. Pero hacia el resto de los controles de entrada y salida no exige que tenga INT-A, con lo cual acepta pedidos de interrupción simples. Y él se encarga de poner los identificadores para el microprocesador, para la CPU. Entonces, ¿cómo se conecta esto? Es algo así.

Tengo la CPU. Tengo la memoria. Tengo el controlador de interrupciones. Y tengo los controladores. Simado. Los controladores de entrada y salida están acá. Todo esto conectado por los buses, como siempre. Y entonces... este tiene el int para acá y recibe el int a de la CPU.

Pero de acá

## 01:56:04 – 02:01:08

solamente recibe lo que llama IRQ, Interrupt Request. O sea, tiene entradas que tiene ese controlador, tiene ocho entradas separadas que denomina IRQ0 a IRQ7 son entradas de pedido de interrupción. ¿Cómo funciona? Cuando un controlador de entrada y salida levanta su salida de pedido de interrupción es recibido y se realiza la detección por flanco o por nivel en el controlador de interrupciones y entonces el controlador de interrupciones le levanta el pedido de interrupciones a la CPU y cuando la CPU decide atenderlo, al levantar la INT A, es este controlador de interrupciones el que coloca el identificador de ese dispositivo.

También es de 8 bits, o sea, esa parte la mantuvieron así. Ese identificador que coloca en el bus se configura en un registro del controlador asociado a la entrada IRQ correspondiente. Entonces, ese controlador se encarga o se le pueden configurar los ocho identificadores que va a presentar, se le va a configurar si hay detecciones por flanco o por nivel en cada una de las entradas en forma independiente, se le va a configurar la prioridad en caso que interrumpan más de uno o uno sobre otro, va a establecer la prioridad de atención, o sea, tiene un conjunto de registros bastante importante, ese control de entrada y salida, o sea, el control de interrupción es pensado como control de entrada y salida, tiene un conjunto bastante importante de registros que permiten configurarle el comportamiento a ese controlador.

Y de esta manera, yo lo único que le exijo al control de entrada y salida es que tenga una salida de prueba de instrucción. Por lo tanto, a partir de ese momento, todos los controladores diseñados para los procesadores Motorola también sirvieron en Intel. De hecho, el PC tiene dos controladores de 8 entradas en cascada, con lo cual en total tienen 15 entradas disponibles, porque una se usa como cascada, es decir, una entrada de IRQ de uno de los controladores, que en definitiva creo que es el IRQ2, se usa para hacer la cascada del segundo controlador.

Y entonces, en total disponibles para entrada-salida hay 15 IRQs distintas. Bueno, dijimos que esto era por hardware. La otra forma de identificar es por software. El equivalente de identificar por hardware es lo que comentábamos hoy cuando, por ejemplo, los teléfonos sonaban distinto o tenían una lamparita que prendía cuando estaba sonando. De manera tal que, por hardware no más, yo podía darme cuenta cuál era el que interrumpía. Si no tengo forma de hacer eso, si no tengo un mecanismo como alguno de estos y simplemente, o por ejemplo, no me alcanzan ocho entradas para la cantidad de controladores que tengo y voy a tener que hacer OR cableado entre varios controladores a la misma entrada, no me va a alcanzar.

con ver el identificador asociado a la entrada. Porque voy a tener múltiples controladores conectados a esa misma entrada. Ya sea por cualquiera de estas situaciones, voy a tener que recurrir a la identificación por software, que en definitiva es el equivalente de ir y levantar de a uno el teléfono hasta encontrar cuál es el que estaba requiriendo lo que estaba llamando.

## 02:01:08 – 02:06:10

Entonces, cuando tengo la identificación por software, la rutina de atención, lo primero que tiene que hacer, o sea, la primera actividad que debe realizar la rutina de atención, una vez que salvo el contexto, es identificar el dispositivo. ¿Cómo hago para identificar el dispositivo? Típicamente tengo que leer el registro de estado del controlador. ¿Se acuerdan que yo les dije? Normalmente hay un bit en el registro de estado del controlador que tiene el mismo valor que la salida de pedido de interrupción. Entonces voy leyendo y el que tenga ese bit prendido va a ser el que está pidiendo y tengo que tenderlo. Las rutinas de identificación por software se pueden implementar de distintas maneras.

Por ejemplo, puedo usar una estrategia, llamémosle, lineal. Cada vez que entro pregunto por el control 1, si no es pregunto por el 2, si no es pregunto por el 3, si no es pregunto por el 4 y así hasta el último. Y listo. Y cuando encuentro uno, lo atiendo y me voy. Termino. ¿Ok? Esa es la estrategia más sencilla de todas. ¿No? Es una especie de case, ¿no?

O una especie de if and else, ¿no? Donde pregunto si el primero es, si no es el segundo, si no es el tercero y así sucesivamente. Cuando encuentro uno que es, lo atiendo y listo. ¿Qué... Digamos, ¿qué efecto lateral me genera una estrategia de software de esas características? ¿Qué estoy o qué termino haciendo en definitiva? No. Comparado con el hardware, sí, con identificar por hardware. Pero cuando tengo más remedio, no es un problema de cantidad de instrucciones. ¿Qué sucede si siempre empieza a preguntar por el mismo?

Por el primero. Sí. Definitivamente estás estableciendo una jerarquía. Estás estableciendo una prioridad que en caso que además sea muy demandante a alguno de los controladores que están al principio de tus preguntas, vas a hacer un desbalanceo en prejuicios de demás. O sea, siempre comenzar preguntando por el mismo le establece una prioridad de alguna manera a ese o a los primeros. Entonces, un algoritmo lineal tiene el problema de que establece jerarquía.

¿Conocen algún mecanismo para evitar la jerarquía esa? ¿Conocen algún procedimiento, algún algoritmo que lo evite? ¿O se les ocurre alguna forma de evitarlo? Sí. Sí. Pero, ¿y si el primero no fue atendido? ¿No es el que pedía? Que vaya rotando, puede ser, ¿sí? ¿Cuál es la prioridad? Sí, quizás es medio complicado de implementar. Hay un mecanismo muy fácil que se llama round robin.

Y cogiste simplemente en la siguiente vez que entro, pregunto por el siguiente al último que atendí. Me tengo que acordar simplemente cuál fue el último que atendí. Y comienzo con el siguiente. Es un poco más simple que armar una cola de prioridades, es eso que planteaba el

## 02:06:10 – 02:11:05

compañero. Porque acá solamente me tengo que acordar de cuál fue el último. Y entro y pregunto por el siguiente. Entonces, de esa manera distribuyo la probabilidad de preguntar por uno antes que otro. Como siempre voy a entrar y preguntar por el siguiente al último que encontré ocupado o que encontré pidiendo, ese mecanismo me asegura mayor equidad en la atención a los controladores. Otra variación, otro aspecto de la rutina de atención en el punto que tiene que identificar es qué hago después que termino de atender a uno que encontré.

Si mi pedido de interrupción es con detección por nivel, lo más fácil es hacer ¿qué? Cuando encontré a uno y lo atendí. ¿Qué es lo más fácil de hacer a continuación? Eso no lo chequeé del software, eso lo chequeé de la CPU. Yo no puedo leer el estado de la entrada de pedido de interrupción. No hay forma. Es más fácil. Me voy. Termino. Si hubiera otro pidiendo, ¿qué va a suceder?

Cuando salgo, cuando termino la rutina de interrupción, ¿no? ¿No? Va a suceder que hay un nuevo pedido porque está pendiente. La entrada está en 1. Por nivel, mientras haya un 1, hay un pedido. Voy a entrar de vuelta. Lo encontraré, lo atenderé y me voy. ¿Cuánta detección por flanco? ¿Esa estrategia funciona? Por lo que vimos hoy, esa estrategia nos conduce al desastre. Porque si es por flanco, yo encontré a uno, lo atiendo y me voy. Si durante que lo encontré y lo atendí, otro pidió interrupción, esa interrupción quedó oculta.

Ese flanco quedó oculto detrás del nivel 1 que quedó la entrada porque el primero que me pidió interrupción no soltó, no bajó, no desactivó su pedido hasta que fue atendido y ahí está bien el problema que dejo colgado el mecanismo de interrupciones. Con lo cual, claramente la estrategia no es lo atiendo y me voy. Por lo menos tengo que ir a revisar los demás hasta encontrar si hay otro que está pidiendo interrupción, en cuyo caso lo atiendo y Y entonces, en ese caso, bueno, tampoco me puedo ir porque podría haber sucedido que otro más abajo esté todavía pidiendo interrupción. Está bárbaro. ¿Y cómo salgo?

¿Por qué? A ver, para la grabación, lo que el compañero dice es que la solución es dar una vuelta completa sin encontrar a ninguno que haya pedido. Y la pregunta mía es, ¿por qué ella te asegura que te puede decir? No. No, suponga que yo arranqué acá, la atendí, con eso diste vuelta, cuando vine para acá, este pidió. Vamos a hacer una cosa, vamos a no espolear de todo. La solución del compañero es la solución, pero ahora tienen que pensar por qué. Me tienen que justificar la vez que viene por qué.

Así que vamos a dejar por acá y el viernes retomamos con la explicación que me va a dar el compañero o alguno de ustedes que quiera ayudar.
