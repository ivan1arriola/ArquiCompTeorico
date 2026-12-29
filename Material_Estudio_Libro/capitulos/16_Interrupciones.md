# Capítulo 16 · Interrupciones {#cap-16}

## En el examen

Es el tema con más peso en los problemas: en los seis exámenes más recientes (dic. 2024 a jul. 2026), **5 de los 12 problemas** fueron de E/S con interrupciones, y en todo el catálogo hay **41 problemas y 18 preguntas** del tema (tabla completa en "Del catálogo", al final del capítulo). El problema típico describe un dispositivo con puertos de solo lectura o solo escritura, una o más interrupciones (a veces un timer) y pide programar todas las rutinas en C y, a veces, compilarlas a 8086. Para aprobar hay que tener bien un problema entero y dos preguntas, así que este es el candidato natural a "problema seguro".

**Objetivos de aprendizaje 2026** (E/S [Uso] e Interrupciones [Evaluación]): *describir y comparar los distintos mecanismos de identificación de interrupciones* [Comprender]; *explicar las diferencias entre las técnicas de interacción con la E/S de polling e interrupciones* [Analizar]; *programar rutinas de atención a la interrupción e integrarlas de manera de resolver problemas que impliquen dispositivos de E/S e interacciones con el mundo físico* [Crear]. En "Arquitectura de estudio": *describir el mecanismo de atención a la interrupción en la arquitectura presentada en el curso* [Recordar] y *compilar programas a lenguaje ensamblador… incluyendo el manejo de la entrada/salida y las interrupciones* [Aplicar].

::: clave
**La idea en una frase.** Un problema de E/S se resuelve como una **máquina de estados**: las variables globales guardan el estado, cada rutina de interrupción es un evento que lo cambia, y las salidas se escriben con `out` en los puertos.
:::

## La Nota 16 completa

Lo que sigue es el texto íntegro de las *Notas de Teórico: Interrupciones* (archivo `Notas_16_Interrupciones_2026_v4.6.pdf`; la portada dice versión 4.4 – 2026), con sus figuras. Los recuadros intercalados son aportes que no están en la Nota.

<!-- Nota 16, p. 2 -->

### 16.1 Introducción

En este capítulo veremos el último de los componentes esenciales de la arquitectura von Neumann: el manejo de interrupciones.

Este concepto es habitualmente difícil de entender en los cursos básicos de computación porque se aparta de lo que “intuitivamente” pensamos de la ejecución de un programa: siempre pensamos que la próxima instrucción (o sentencia) que se ejecuta de un programa es la que está escrita a continuación en el código, o siendo más precisos (para contemplar los saltos) la que está a continuación en la lógica de ejecución del programa.

Esto, que parece hasta de perogrullo, sin embargo no es cierto debido justamente al mecanismo de interrupciones que se utiliza en todos los sistemas que se basan en los conceptos de programa almacenado.

Primeramente veremos una justificación de por qué es conveniente utilizar un mecanismo de este tipo, para luego presentar una definición de lo que es una interrupción.

### 16.2 Justificación del Manejo de E/S por Interrupciones

#### 16.2.1 Técnica de “Poleo”

Imaginemos la siguiente situación: tenemos un computador al que se le conecta una “terminal tonta” mediante un puerto de comunicaciones serial. Una terminal de este tipo consiste en una pantalla capaz de desplegar caracteres y un teclado. En la pantalla se despliegan los caracteres recibidos por la conexión serial, mientras que las teclas digitadas en el teclado son enviadas como caracteres por dicha conexión.

Complementemos el cuadro diciendo que en el computador se ejecuta un programa de edición básica de texto (que va mostrando en la pantalla de la terminal el texto que va digitando el usuario en el teclado de la misma).

Una forma de diseño de este programa implica que el programa esté en un “loop” (con una estructura tipo while) esperando por la aparición de un carácter en el puerto serie del computador al que está conectado el terminal. Cuando éste aparece lo procesa para desplegarlo en la pantalla, mueve el cursor un lugar hacia delante (eventualmente cambiando de línea) y vuelve al bucle de espera por un nuevo carácter.

Supongamos por un momento que se necesitan 1000 instrucciones de máquina para procesar un carácter recibido en el puerto serie. Si tenemos en cuenta que un hábil digitador es capaz de teclear del orden de 60 palabras por minuto y considerando que una palabra promedio tiene del orden de 5 letras, concluimos que la tasa de ingreso de caracteres es:

```
60 palabras/minuto × 5 letras/palabra = 300 letras/minuto = 5 letras/segundo
```

Esto significa que el tiempo entre que el usuario digita una letra y la siguiente es del orden de 0,2 segundos (200 ms).

Supongamos que el procesador de este computador tiene una capacidad de proceso de 1 MIPS (Millón de Instrucciones Por Segundo). Esto significa que en 200 ms puede ejecutar 200.000 instrucciones. De ellas requiere 1000 para procesar la tecla, mientras que las restantes 199.000 se desperdician en el “loop” de espera.

::: libro
**Stallings (8.ª ed.), sec. 7.3–7.4, p. 225–228, Tabla 7.1.** Stallings clasifica las técnicas de E/S en tres: **E/S programada** (la CPU espera consultando el estado, que es el "poleo" de la Nota), **E/S por interrupciones** (la CPU da la orden, sigue con otra cosa y el módulo de E/S la interrumpe cuando está listo) y **DMA** (la transferencia entre E/S y memoria no pasa por la CPU). La E/S por interrupciones elimina la espera inútil, pero cada palabra transferida igual pasa por la CPU (p. 228).
:::


<!-- Nota 16, p. 3 -->

Una idea que surge casi enseguida es: ¿por qué no utilizar esas “instrucciones muertas” para atender los requerimientos de otros usuarios? Podríamos, por ejemplo, conectar múltiples terminales “tontas” con un programa de edición de texto que fuera consultando los distintos puertos de comunicación serie de forma de detectar los caracteres que vayan llegando y procesando los mismos.

Si bien esto es posible surge el inconveniente que el programa de edición de texto debería ser adaptado (modificado) cada vez que se agrega o se quita una conexión de terminal y aún en el caso que pensáramos en un mecanismo más dinámico que la re-compilación (ej: un array dinámico de direcciones de puertos serie "activos" parametrizable en tiempo de ejecución) tendríamos la restricción que el programa cumpliría la misma función para todos los usuarios conectados.

Obviamente que esta restricción también podríamos levantarla haciendo programas "combinados" que atendieran múltiples tipos de requerimientos (editores de texto, compiladores, planillas de cálculo, procesadores de imágenes, etc, etc) pero es evidente que las combinaciones serían muchas y el código sería cada vez más complicado para poder "polear" distintos puertos de comunicación serie e invocar los módulos apropiados en cada caso.

La solución que se encontró a este problema es, en definitiva, la existencia de un programa (denominado Sistema Operativo) que se encarga del manejo de los controladores de comunicación y le pasa los caracteres a los programas apropiados. Y para no desperdiciar instrucciones en bucles ociosos se recurre a la técnica de que el controlador de E/S que maneja la comunicación tenga la capacidad de "avisar" cuando dispone de un carácter para ser procesado. El mecanismo de aviso es justamente a través de las interrupciones.

#### 16.2.2 Sincronización con la E/S

Otra razón por la cual se utiliza este mecanismo tiene que ver con la eficiencia del acceso a los dispositivos de entrada/salida y, en particular, a los dispositivos de almacenamiento masivo.

Una gran proporción de los programas utiliza las unidades de disco para almacenar la información que requieren procesar y para guardar el resultado de ese proceso en los denominados sistemas de archivos. Estos dispositivos involucran habitualmente elementos mecánicos en su construcción (ej: discos que giran y que son leídos por una cabeza que se desplaza movida por un "actuador"). Los "tiempos de respuesta" de los dispositivos mecánicos son siempre varios órdenes de magnitud más lentos que los electrónicos. Por ejemplo un disco moderno tiene un muy buen tiempo de acceso (se denomina así al tiempo promedio para acceder al bloque de información grabado en alguna de sus pistas) respecto a los diseños originales, estando actualmente por debajo de los 10 ms. Sin embargo ese tiempo es "una eternidad" si lo comparamos con el tiempo de acceso de una memoria electrónica (entre 10 ns y 100 ns).

Esta situación lleva al hecho que si un programa requiere un dato de un disco debe esperar del orden de 10 ms para poder disponer de él. Aún si tomamos el ejemplo del procesador de 1 MIPS (en la práctica hoy se utilizan procesadores capaces de ejecutar cientos de MIPS) vemos que durante ese tiempo de espera el procesador podría haber ejecutado del orden de 10.000 instrucciones. Por esto realizar la sincronización de la entrada/salida mediante la técnica de enviar el comando correspondiente y quedarse a esperar la respuesta resulta en algo sumamente ineficiente.

<!-- Nota 16, p. 4 -->

Al igual que en el caso de las terminales tontas, aquí conviene utilizar el procesador para ejecutar otros programas mientras los controladores de E/S, con su inteligencia propia, realizan la operación requerida y cuando terminan "avisan" que los datos ya están disponibles en algún lugar accesible a tiempos "electrónicos" (ej: un "buffer" en el controlador de E/S ó incluso en la propia memoria del sistema).

Al igual que en el caso anterior la solución pasa por un programa especial (el Sistema Operativo) que se encargue de la E/S y por el mecanismo de interrupciones que habilite la posibilidad de avisar de la culminación de la operación de E/S solicitada.

### 16.3 Definición

Una definición de interrupción puede ser:

> *Una interrupción consiste en un mecanismo que provoca la alteración del orden lógico de ejecución de instrucciones como respuesta a un evento externo, generado por el hardware de entrada/salida en forma asincrónica al programa que está siendo ejecutado y fuera de su control.*

::: docente
**La fábula de C.P.U. Rodríguez** (Teórico 2022, clase 17, 00:40:21–00:55:31). El docente explica el tema con un estudiante, "C.P.U. Rodríguez", que estudia para el examen y no quiere ser interrumpido. Puede ponerse auriculares y no oír ni el timbre ni el teléfono (eso es **enmascarar**: ignorar todos los pedidos) o desconectar solo el teléfono y seguir atendiendo la puerta (eso es **deshabilitar** un dispositivo puntual). El timbre y el teléfono son los controladores de E/S y la campanilla es el pedido de interrupción. En la clase 18 (00:10:03) retoma la fábula para presentar 16.7.
:::


En forma alternativa se puede decir que:

> *Una interrupción consiste en un mecanismo que le permite al hardware la invocación de una rutina fuera del control del programa que está siendo ejecutado.*

Analicemos el contenido de la primera definición que hemos dado. Por un lado decimos que se trata de un mecanismo, cuyos detalles veremos más adelante, que provoca la alteración del orden lógico de ejecución de instrucciones. Esto significa que cuando ocurre una interrupción la próxima instrucción a ser ejecutada no es la que corresponde a la secuencia lógica de instrucciones del programa que se está ejecutando, que vendría a ser la apuntada por el IP (Instruction Pointer), sino que dicha secuencia se modifica y se pasa a ejecutar otra instrucción (concretamente la primera de la rutina de servicio de la interrupción correspondiente al pedido atendido).

Por otro lado nos referimos a que es en respuesta a un evento externo, que está generado por el hardware de entrada/salida, es decir que no es el programa que lo genera (al menos no en forma directa), siendo provocado por el hardware, en particular el asociado a los dispositivos de entrada/salida, más concretamente: los controladores de E/S.

Y finalmente se menciona que es asincrónico y fuera de su control, lo que significa que el programa que está siendo ejecutado no tiene control sobre el momento en que este mecanismo se dispara, ni sobre la propia ocurrencia del fenómeno. Es decir que, en particular, no hay sincronismo entre la ejecución del programa y la, eventual, invocación a esa rutina "especial" disparada por la interrupción.

### 16.4 Pedido de Interrupción

El mecanismo de interrupción comienza con el pedido de interrupción ("interrupt request") generado por un controlador de entrada/salida.

Este pedido se genera a raíz de alguna condición detectada por el controlador (ej: dispone de un dato para ser leído por la CPU, terminó de ejecutar la lectura del sector de disco solicitada, hay una condición de error en el byte recibido por la línea de comunicaciones, etc, etc).

Las condiciones que generan el pedido varían de acuerdo al tipo de controlador que

<!-- Nota 16, p. 5 -->

se trate y de acuerdo a como esté configurado el mismo. Hay controladores capaces de solicitar interrupciones ante determinadas y diferentes condiciones de error, pero que pueden ser programados para no hacerlo a través de bits que habilitan/deshabilitan la posibilidad que una situación particular pueda generar, o no, una interrupción.

Los controladores de E/S disponen de una señal de salida (habitualmente denominada INT ó INTR ó IRQ) que toma el valor "1" cuando el controlador interrumpe. Normalmente esa salida es el reflejo hardware de un bit del registro de ESTADO. Es decir que el nivel actual (0 ó 1) de la señal INT del controlador de E/S puede leerse en un bit de dicho registro. Este bit de "pedido de interrupción pendiente" y su correspondiente reflejo en el hardware permanece en nivel alto hasta que la rutina de atención de la interrupción realice alguna operación sobre los registros del controlador de E/S que satisfaga el pedido, con lo cual el controlador procederá a pasar ese bit (y su salida INT) a 0. Cuál es esa acción dependerá del controlador y, posiblemente, de la condición que provocó el pedido. Algunos pedidos de interrupción se satisfacen con la lectura del registro de estado, otros requieren de la lectura de algún registro adicional, otros requieren de la escritura de un registro, etc.

En las CPUs también existe esta señal, que recibe denominaciones similares (INT, IRQ, etc), pero que es de entrada. Esta entrada es la que el hardware de la CPU consulta para determinar si hay algún pedido de interrupción por parte de algún controlador de E/S.

Luego lo veremos en mayor detalle pero adelantemos que la CPU chequea la existencia de un pedido de interrupción al finalizar la ejecución de cada instrucción. Si detecta una solicitud, procede a desencadenar el mecanismo que desemboca en la ejecución de la rutina de servicio de la interrupción, luego de la cual se pasa a ejecutar la próxima instrucción del programa interrumpido (la que se hubiera ejecutado si no hubiera existido la interrupción), siempre que no exista un nuevo pedido de interrupción, en cuyo caso se desencadenará un nuevo proceso de invocación a la rutina de servicio que corresponda.

De acuerdo a la forma que la CPU detecta que hay un pedido de interrupción se distinguen dos casos: detección por nivel y detección por flanco.

#### 16.4.1 Detección por Nivel

En este caso la CPU reconocerá que hay un pedido de interrupción pendiente mientras su entrada INT esté en el nivel lógico alto ("1").

Esto significa que toda vez que la CPU detecte esa entrada en alto, desencadenará la invocación a la rutina de atención, incluso cuando haya terminado recién de ejecutar una rutina de interrupción.

#### 16.4.2 Detección por Flanco

En este caso lo que interesa a los efectos de determinar que existe un requerimiento de interrupción es la existencia de un cambio de nivel bajo ("0") a alto ("1"), es decir un flanco, en la entrada INT.

::: docente
**El pedido siempre es por nivel; lo que cambia es la detección** (Teórico 2022, clase 17, 01:10:42–01:15:43). Los controladores de E/S trabajan siempre por nivel: dejan la salida en 1 "con la manito levantada" hasta que la rutina hace lo que el controlador considera atención. Lo que puede ser por nivel o por flanco es la **detección** en la CPU. Como varias salidas se juntan en OR cableado en una sola entrada, con detección por flanco un segundo pedido que llega mientras la entrada ya está en 1 no produce flanco.
:::


Es decir que no importa el valor absoluto actual de la entrada INT, lo que se tiene en cuenta es si existió un cambio de 0 a 1. Si hubo un flanco y aún no ha sido invocada la rutina de atención, la CPU lo hace y da por cumplido el pedido.




Luego veremos que esto tiene sus implicancias en el diseño de las rutinas de servicio a las interrupciones.

<!-- Nota 16, p. 6 -->

#### 16.4.3 Circuito Equivalente de la entrada INT

La entrada INT tiene el siguiente circuito lógico equivalente:

![](figuras/n16/circuito-int.png){width=60%}

La entrada INT a la CPU alimenta la entrada de reloj de un flip-flop D cuya entrada D está en nivel lógico alto ("1"). Esto hace que en cada flanco ascendente de INT el flip-flop adopte el valor "1" en su salida Q. La salida del FF y la propia entrada INT se presentan a un multiplexor cuya entrada de control selecciona si la salida INT-Interno corresponde directamente a la señal INT (cuando es por nivel) ó a la señal Q (cuando es por flanco). Esta entrada de control del multiplexor permite configurar si la CPU va a trabajar por nivel o por flanco en su entrada de pedido de interrupción. Finalmente la CPU activa la señal Borro- Pedido-Int cada vez que invoca a la rutina de servicio de la interrupción de forma de pasar el FF a 0. La señal INT-Interno es la que la CPU consulta para determinar si hay un pedido de interrupción pendiente.

### 16.5 Atención del Pedido de Interrupción

Cuando la CPU reconoce que hay un pedido de interrupción desencadena el mecanismo de atención a dicha solicitud. Por ahora vamos a considerar que la CPU acepta la interrupción, dejando para más adelante la consideración de en qué casos esto ocurre.

Para atender una solicitud de interrupción, la CPU realiza los siguientes pasos:

- "termina" de ejecutar la instrucción actual. Notemos que utilizamos las comillas para señalar que, en realidad, lo que ocurre es que la CPU consulta si hay un pedido de interrupción al final del ciclo de instrucción, luego de la etapa de "write" y antes del siguiente "fetch". Esto se traduce en que el pedido de interrupción debe esperar hasta el final de la ejecución de la instrucción para que sea efectivamente detectado como tal.
- salva el valor actual del puntero de instrucción (IP), como forma de poder regresar a ejecutar la siguiente instrucción del programa que fue interrumpido, luego de la ejecución de la rutina de servicio a la interrupción. Es de destacar que las distintas arquitecturas realizan esta actividad de diferentes formas. Podemos distinguir básicamente dos:
    - utilizando un stack. Esta vía es la habitual en las arquitecturas que implementan un stack por hardware, como es el caso de los procesadores Intel.
    - utilizando un registro. Esta vía es la habitual de las arquitecturas RISC, en particular la SPARC.

::: libro
**Stallings (8.ª ed.), sec. 7.4, p. 229–230, Fig. 7.6 y 7.7.** La secuencia de hardware y software coincide con la de la Nota: el dispositivo pide, la CPU termina la instrucción, reconoce el pedido, apila PSW y PC, carga el PC con la dirección de la rutina; la rutina salva los registros que usa, procesa, los restaura y al final se restauran PSW y PC. Stallings llama PSW (*program status word*) a lo que en el 8086 es el registro de FLAGS.
:::


<!-- Nota 16, p. 7 -->

También es de destacar que hay arquitecturas que salvan adicionalmente otros registros. Por ejemplo los procesadores Intel salvan el registro que contiene el estado del CPU (el registro de FLAGS) incluyendo los bits de condición (Zero, Negative, Carry, oVerflow) (en x86 el bit N se denomina S, por Sign) que generó la ALU en la última instrucción ejecutada. En el mismo caso de Intel x86 además, como consecuencia de utilizar un modelo de direccionamiento de memoria segmentado, salvan el registro que contiene el identificador del segmento de código del programa que fue interrumpido.

- identifica el controlador de E/S que realizó el pedido de interrupción. Veremos este tema en el siguiente punto.
- obtiene la dirección de la rutina de servicio de la interrupción correspondiente al controlador identificado. También hay distintas formas de implementar esto, aunque la mayoría son variaciones sobre el concepto de vector de interrupciones.
    - la arquitectura Intel x86 utiliza un identificador de 8 bits del pedido de interrupción como índice a una tabla (el vector de interrupciones) que en cada entrada tiene la dirección absoluta de la rutina de interrupción asociada, formada por el segmento (valor a cargar en el registro de segmento de código) y el desplazamiento dentro del segmento (valor a cargar en el puntero de instrucción) de la dirección de memoria de la primera instrucción de la rutina de interrupción.
    - la arquitectura SPARC utiliza también un identificador de 8 bits para el pedido de interrupción, el cual multiplica por 16 antes de sumarle el valor contenido en un registro especial (el Trap Base Register, ó registro base de "traps", nombre que le da SPARC a las interrupciones) para formar la dirección a la cual se va a pasar el control. De esta forma tenemos una especie de tabla que almacena las primeras 4 instrucciones (SPARC tiene instrucciones de largo fijo de 4 bytes) de cada rutina de interrupción.
- enmascara las interrupciones. Esto significa que inhibe la aceptación de nuevos pedidos de interrupción hasta tanto ocurra uno de los siguientes eventos: se retorne de la rutina de servicio de la interrupción (todas las arquitecturas tienen una instrucción específica para hacer esto) ó el código de la rutina de servicio habilite en forma explícita (a través de una instrucción) la posibilidad de aceptar nuevas interrupciones. Esto lo hace con el fin de que múltiples interrupciones simultáneas (desde el punto de vista del mecanismo de detección) no sobre-escriban los lugares que se están utilizando para salvar el puntero de instrucción u otros registros vitales para poder retornar sin inconvenientes al programa originalmente interrumpido. De esta forma le permiten a la rutina de interrupción tomar los recaudos apropiados para evitar esto y recién luego, si corresponde y tiene sentido para el sistema en su globalidad, proceder a habilitar nuevamente las interrupciones.
- pasa a ejecutar la rutina de servicio a la interrupción (ó rutina de interrupción a secas), cargando en el puntero de instrucción la dirección de la primera instrucción de dicha rutina.

### 16.6 Identificación del Controlador que solicita la Interrupción

Es normal que un sistema tenga múltiples controladores de E/S. Por tanto hay que tener un mecanismo que permita saber cuál controlador de E/S generó un pedido concreto de atención mediante el mecanismo de interrupción.

<!-- Nota 16, p. 8 -->

Las soluciones a este problema son variadas y pueden estar basadas en el hardware o en el software.

#### 16.6.1 Identificación por Hardware

##### 16.6.1.1 Líneas INT/IRQ independientes en la CPU

En este caso el propio CPU tiene múltiples entradas INT (numeradas, por ej: INT0, INT1, INT2, etc) y la idea es conectar un controlador de E/S a cada una de ellas. La identificación es entonces por hardware y directa: el controlador que está pidiendo la interrupción es el que está conectado a la entrada INTn donde se detecta la solicitud. En este caso hay una dirección de la rutina de servicio a la interrupción por cada línea de pedido disponible.

En algunos casos, como en el ejemplo de la arquitectura SPARC, las entradas de solicitud de interrupción están codificadas. Esto quiere decir que el SPARC en vez de tener 16 entradas de solicitud independientes, tiene 4 entradas en las cuales se presenta el código binario del pedido de interrupción (el código 0 indica que no hay pedido). Esto exige la inclusión de un hardware de codificación externo a la CPU de forma de convertir las entradas de solicitud individual a las entradas codificadas de la CPU.

##### 16.6.1.2 Mecanismo INT/INTA

Este mecanismo fue diseñado por Intel para sus primeros microprocesadores de 8 bits (8080 y 8085) y luego mantenido en las sucesivas familias arquitectónicas que los sucedieron. La idea es que el CPU dispone de una única entrada de pedido de interrupción INT, a la cual se conectan en modalidad OR-cableado todos los pedidos de interrupción de los distintos controladores de E/S. También dispone de una salida denominada INTA (Interrupt Acknowledge) que le avisa al controlador de E/S que ha sido aceptada su solicitud de interrupción y le indica con esa señal que coloque en el bus de datos su identificación. La CPU entonces realiza una lectura del bus de datos y obtiene el identificador.

Este procedimiento se extiende para el caso de múltiples controladores mediante el encadenamiento de las señales INTA (los controladores de E/S que soportan este mecanismo tienen una entrada y una salida INTA) según el siguiente esquema:

![](figuras/n16/inta-cadena.png){width=68%}

De esta manera cuando la CPU inicia el ciclo de atención a un pedido de interrupción y levanta su señal de salida INTA, la misma se va propagando por los distintos controladores en forma encadenada. De esta forma el primer controlador de la cadena que tenga un pedido de interrupción pendiente procederá a no continuar con la propagación de

<!-- Nota 16, p. 9 -->

la señal INTA hacia los restantes controladores y será él quien coloque en el bus de datos su identificador.

Esto establece una prioridad implícita en la forma de interconectar los controladores, ya que los que estén más cerca de la CPU tendrán la posibilidad de ser atendidos antes en caso de coincidir en el tiempo con un pedido de otro controlador que esté más distante (en "saltos de INTA") de la CPU.

Este mecanismo, si bien técnicamente es viable, parte del supuesto que cada controlador de E/S existente tendrá su propio identificador (fijado en el hardware). Esto sumado al hecho que inicialmente se reservaron solamente 8 bits para dicho identificador llevó a que no fuera posible acomodar las distintas variantes de controladores que los distintos fabricantes diseñaban. Esto sumado al hecho que solamente los microprocesadores de Intel tenían este mecanismo, llevó esta propuesta al fracaso comercial y en poco tiempo la propia Intel debió reconocer que no podía imponer a la industria su idea y generó el concepto de controlador de interrupciones como forma de permitir que un controlador de E/S que no estuviera diseñado para usar este mecanismo pudiera de todos modos conectarse a un sistema con INTA.

##### 16.6.1.3 Controlador de Interrupciones

En particular se utiliza en la arquitectura x86 como forma de compatibilizar el mecanismo INT/INTA con controladores de E/S que no lo utilicen. La idea es que un controlador de interrupciones posee múltiples líneas de entrada de solicitud INT (en el caso del 8259 de Intel se denominan IRQ) para la conexión de los pedidos de interrupción de los diferentes controladores de E/S. Tiene, a su vez, una única salida de pedido de interrupción INT con su correspondiente INTA para implementar el mecanismo de identificación por hardware.

![](figuras/n16/controlador.png){width=68%}

Cuando un controlador de E/S solicita una interrupción, el controlador de interrupciones genera el pedido a la CPU a través de la señal INT. La CPU cuando acepta la interrupción activa la señal INTA y en ese momento es el controlador de interrupciones quien coloca en el bus de datos la identificación que está asociada a la entrada IRQ por la que llegó el pedido. El controlador de interrupciones es configurable y tiene registros en los cuales se puede almacenar cuál es la identificación que presentará para cada una de las líneas IRQ. De esta forma al inicializar los contenidos de estos registros se puede configurar dinámicamente cuáles identificadores se utilizarán para los distintos controladores de E/S que se conecten en las distintas entradas de requerimiento de interrupción.

::: libro
**Stallings (8.ª ed.), sec. 7.4, p. 231–232.** Hay dos problemas de diseño: identificar qué dispositivo interrumpió y decidir cuál atender si hay varios. Para identificar, cuatro técnicas: **varias líneas de interrupción** (poco práctico tener muchas, así que igual se comparten), **sondeo por software** (la rutina lee el registro de estado de cada módulo; es lento), **cadena *daisy chain*** (un sondeo por hardware: el reconocimiento se propaga por los módulos y el que pide pone en el bus un **vector**, por eso se llama *interrupción vectorizada*) y **arbitraje de bus** (el módulo primero gana el bus y después pide). En todas, el orden (de líneas, de sondeo o en la cadena) define la prioridad. El 8086 usa el controlador **82C59A** (p. 232–233), que es el 8259 de la Nota.

**Mano (3.ª ed.), sec. 11-5, p. 409–410, Fig. 11-12.** El sondeo por software tiene una dirección de salto común y prueba las fuentes en orden de prioridad; si hay muchas, puede tardar más de lo que el dispositivo tolera. En la cadena, el dispositivo de mayor prioridad va primero; el reconocimiento entra por PI (*priority in*) y sale por PO (*priority out*) solo si el dispositivo no está pidiendo; si pide, pone 0 en PO y coloca su **dirección de vector** (VAD) en el bus de datos.
:::

::: examen
La identificación del controlador se preguntó en el **Parcial 2020, Pregunta 4**, el **2.º parcial 2024, Pregunta 1** y el **2.º parcial 2025, Pregunta 4** (con solución oficial en cada PDF). La respuesta esperada para el 8086 es el controlador de interrupciones con INT/INTA; como "otra técnica", cualquiera de las de 16.6.
:::


<!-- Nota 16, p. 10 -->

#### 16.6.2 Identificación por Software

Esta categoría aplica cuando todos los controladores de E/S conecten su salida de pedido de interrupción en OR-Cableado a la única entrada INT de la CPU. Más genéricamente aplica cuando hay múltiples controladores conectados en OR a la misma entrada de INT, sea ésta única o no. En esta situación la rutina de servicio de la interrupción debe tener una parte inicial que consista en el recorrido de los distintos controladores de E/S, leyendo los registros de estado hasta encontrar aquél que tenga su bit de "pedido de interrupción" en "1". En ese caso se invocará a la sub-rutina asociada a ese controlador específico.

Como la entrada de INT es el OR de todos los pedidos de los controladores, para el caso de que la CPU detecte por nivel no corro el riesgo de dejar de atender a algún controlador, aún en el caso que la estrategia de la rutina de atención sea del estilo "encuentro el primer controlador con solicitud pendiente, lo atiendo y salgo de la rutina de servicio de interrupción". Pero en el caso de la detección por flanco existe ese riesgo como vamos a analizar a continuación.

Para entender el problema analicemos el siguiente diagrama de tiempos, donde se muestra por un lado las salidas de pedidos de interrupción de dos controladores A y B y por otro el OR de ambas (que es lo que la CPU ve a su entrada de pedido de interrupción).

![](figuras/n16/tiempos-or.png){width=45%}

En el diagrama se muestra que primero ocurre el pedido de interrupción del controlador A, el cual provoca que la entrada a la CPU pase también a 1 (esto es porque es el OR cableado). Antes que la rutina de servicio a la interrupción llegue a ejecutar la acción que satisface el requerimiento del controlador A, el controlador B pasa su salida a 1, indicando que también tiene un pedido de interrupción para ser procesado. En la entrada a la CPU ese cambio no se ve reflejado porque al ser un OR, resulta que 1 OR 0, ó 1 OR 1 da el mismo resultado. Luego en el diagrama de tiempo se muestra que la salida del controlador A pasa a 0, en el momento que la CPU, luego de haber identificado que el controlador A está solicitando interrupción, ejecuta la instrucción que corresponde a lo que el controlador de E/S entiende como condición para dar por satisfecho su requerimiento. Notemos que si bien INT-A pasa a 0, la entrada de pedido de interrupción a la CPU sigue en 1 (porque INT-B sigue en ese valor).

Analicemos que pasaría si en este momento y en esta situación, enseguida después de haber detectado y procesado el pedido del controlador A, la rutina de servicio de la interrupción termina su ejecución y el control retorna al programa que fue interrumpido.

Si la detección es por nivel esto no representa un problema, porque de darse esta situación el pedido de interrupción del controlador B sigue vigente y el mecanismo de

<!-- Nota 16, p. 11 -->

atención al pedido de interrupción se disparará inmediatamente de nuevo.

Pero en cambio si la detección es por flanco y sucede la situación descripta, la rutina de servicio de la interrupción no será invocada nuevamente porque a los efectos de la CPU la solicitud del controlador B no existió, ya que el flanco que hubiera generado en la entrada INT quedó "enmascarado" por el nivel alto que ya existía en ese momento como consecuencia del pedido, aún no satisfecho, del controlador A. En otras palabras: el controlador B queda sin ser atendido. Y lo que es peor, si el controlador A (o cualquier otro controlador que estuviera conectado a esa línea de entrada) pide una nueva interrupción, ésta tampoco sería detectada. Es más: todo el mecanismo de interrupciones queda bloqueado.

Enfrentado a este problema una primera solución que viene a la mente es que la rutina de servicio de la interrupción consulte el estado del controlador B antes de terminar su ejecución. Si el controlador B tiene un pedido pendiente se lo atiende y entonces su salida baja a 0 y se resuelve el tema. ¿Se resuelve? Falso. Porque si bien resolvimos la situación concreta analizada, es fácil ver que si mientras estoy atendiendo al controlador B, el controlador A vuelve a pedir interrupción y al terminar de procesar el B la rutina de servicio termina, estaremos en un problema similar (sólo que esta vez será el A el que bloquea el mecanismo). Esta situación podría repetirse múltiples veces, con lo que parecería no haber solución al problema. Sin embargo existe una estrategia de diseño de la rutina de servicio que permite que el sistema de pedidos de interrupción no se tranque al utilizar detección por flanco con múltiples controladores en la misma línea de solicitud. Esta estrategia será motivo de un ejercicio práctico, aunque se puede adelantar que la misma tiene que ver con asegurarse de alguna forma que la entrada INT estuvo en algún momento en 0, con lo que no interesa el estado de dicha entrada al momento de salir de la rutina de servicio de la interrupción. Si esto ocurrió (INT estuvo en 0 en algún momento), entonces se habrá detectado un nuevo flanco y por tanto si el flanco existió la rutina de atención será invocada nuevamente.

::: docente
**Por qué funciona "dar una vuelta completa sin encontrar ninguno"** (Teórico 2022, clase 18, 00:05:01–00:10:03). La rutina atiende a un controlador y vuelve a recorrer a todos; solo sale cuando recorre **una vuelta completa, contada desde el último que atendió, sin encontrar ningún pedido**. Eso no asegura que al salir nadie esté pidiendo, pero sí que **en algún momento del recorrido todos estaban en 0**, o sea que la entrada INT estuvo en 0. Entonces, si alguno pide después, hubo un flanco, la CPU lo detecta y la rutina se vuelve a invocar. Cada vez que encuentra uno que pide, lo atiende y reinicia la vuelta completa.
:::

```c
// Recorrido "vuelta completa" para N controladores en OR cableado con detección por flanco
void interrupt rutina() {
    int i = ultimo, sin_pedido = 0;       // empieza por el siguiente al último atendido
    while (sin_pedido < N) {              // sale tras N consultas seguidas sin pedidos
        i = (i + 1) % N;
        if (in(ESTADO[i]) & PEDIDO) {     // ¿el controlador i pide?
            atender(i);                   // su salida INT baja a 0
            ultimo = i;
            sin_pedido = 0;               // reinicia la vuelta completa
        } else
            sin_pedido++;
    }
}
```

Este código es **propio** (ilustra el algoritmo de la clase; los nombres `ESTADO`, `PEDIDO` y `atender` son genéricos).

::: examen
El problema del flanco con varios controladores en OR se preguntó en el **Examen de febrero de 2024, Pregunta 4**. Ver los ejercicios resueltos.
:::


### 16.7 Habilitación de Interrupciones

La CPU tiene la capacidad de aceptar o no los pedidos de interrupción de los controladores de E/S. Esta capacidad está implementada de dos maneras, una general y otra selectiva, a las que denominaremos enmascaramiento y deshabilitación, sólo a los efectos de distinguirlas en la denominación.

- **enmascaramiento:** en este caso la CPU posee la propiedad de poder inhibir la aceptación de todas las solicitudes de interrupción, sin importar de cuál controlador provengan. Esto se realiza a través del valor de un bit de máscara de interrupción (que recibe el nombre de IM = Interrupt Mask, EI = Enable Interrupt, IF = Interrupt Flag en x86, ET = Enable Traps, etc, dependiendo de la arquitectura), normalmente perteneciente al registro de estado de la CPU (denominado registro de FLAGS, o registro PS por Processor Status). La CPU para determinar si hay un pedido efectivo de interrupción hace el AND de la señal de pedido interno de INT con el valor de este bit y utiliza este resultado para tomar la decisión. Si el bit está en 0 no existirá un pedido efectivo (por más que haya controladores de E/S solicitando interrupción). Si está en 1 los requerimientos de interrupción que hubiera serán procesados. El valor de este bit se cambia mediante instrucciones específicas del set de instrucciones del procesador. A estas instrucciones las denominaremos enable y disable. En un lenguaje de alto nivel las representaremos por los procedimientos enable() y disable().




<!-- Nota 16, p. 12 -->

La CPU pone automáticamente a 0 este bit al invocar a la rutina de servicio de la interrupción. Por ello una rutina de interrupción comienza su ejecución con las interrupciones deshabilitadas y así continuarán a menos que explícitamente sean habilitadas por el código de la propia rutina. La instrucción que provoca la finalización de la rutina de interrupción y el retorno a la ejecución del programa interrumpido vuelve a recuperar el valor anterior del bit (el cual obviamente era 1 porque si no, no se hubiera invocado). También es de señalar que cuando una CPU comienza a funcionar (se le aplica energía por primera vez) también arranca con las interrupciones enmascaradas (deshabilitadas).

::: docente
**Por qué la CPU arranca con las interrupciones deshabilitadas** (Teórico 2014, clase 18, 01:15:56–01:20:57). Aunque el programa esté en una ROM (el ejemplo es un controlador de ascensor), **el vector de interrupciones está en RAM** y al encender tiene basura. Si se aceptara una interrupción antes de cargarlo, la CPU saltaría a una dirección aleatoria. Arrancar deshabilitada le da tiempo al programa para cargar el vector e inicializar los controladores de E/S antes de habilitar.
:::


En todas las CPUs existe una entrada, independiente de la INT, denominada NMI (por Non Maskable Interrupt) que trabaja en forma independiente de la máscara de inhibición y un pedido de interrupción que por ella sea presentado será siempre procesado. La idea de esta entrada es conectar a ella pedidos de interrupción críticos (tales como la falla de la fuente de alimentación ó la detección de un error de paridad en la memoria). En la práctica la arquitectura de los computadores tipo PC no la utilizan.

- **deshabilitación:** en este caso se actúa sobre los controladores de E/S en forma individual, de forma de inhibir su eventual pedido de interrupción. Los controladores de E/S tienen habitualmente un bit en su registro de CONTROL que actúa como máscara para su salida de pedido de interrupción. De hecho la salida tendrá el valor resultante de la ecuación:

    ```
    salida INT = bit INT registro de ESTADO  AND  bit MASK_INT registro de CONTROL
    ```

    Notemos que el bit que refleja la condición de "pedido de interrupción pendiente" del registro ESTADO sigue reflejando si el controlador requiere de la intervención de la CPU. Lo que sucede es que la salida de hardware hacia la CPU queda condicionada al valor del bit de habilitación del registro CONTROL. Este mecanismo permite al programador tener poder de decisión selectivo sobre qué controladores de E/S podrán generar pedidos de interrupción y cuáles no.

::: docente
**La instrucción INT no produce eventos de hardware** (Teórico 2022, clase 18, 01:05:35–01:10:38). "Mucha gente se confunde" y supone que poner `INT n` en un programa fuerza el evento de hardware. No: `INT n` invoca la rutina n por software; el evento de hardware es lo que hace la invocación automática. Para probar una rutina hay que generar el evento real (apretar el botón, mandar un carácter al controlador de comunicaciones).
:::


El bit MASK_INT descripto inhibe totalmente la generación de interrupciones por parte del controlador de E/S. Algunos controladores de E/S disponen también de otros bits de máscara que actúan a nivel diferenciado sobre las distintas posibles condiciones que generan interrupciones. Por ejemplo en un controlador de comunicaciones se pueden generar interrupciones por distintos motivos: recepción de un carácter, error en la línea de comunicaciones, carácter transmitido, cambio en las líneas de control de la comunicación, etc. y el controlador puede tener bits que inhiban en forma individual la generación de solicitudes de interrupción asociadas a cada condición.

### 16.8 Prioridades

Existen dos situaciones que pueden llevar al mecanismo de interrupciones a tener que tomar una decisión acerca de cómo proceder:

- hay dos (o más) solicitudes de interrupción simultáneas
- hay una (o más) solicitud de interrupción mientras se está ejecutando una rutina de servicio de una interrupción previa y las interrupciones han sido habilitadas.

En cualquiera de ellas la decisión dependerá de la existencia de prioridades entre los distintos requerimientos.

<!-- Nota 16, p. 13 -->

#### 16.8.1 Interrupciones Simultáneas

Cuando una CPU o un controlador de interrupciones implementa un mecanismo de prioridades, éste determinará cuál de múltiples solicitudes que ocurran a la misma vez será atendida.

Es de notar que el concepto de simultaneidad no implica que los pedidos de interrupción lleguen exactamente en el mismo instante del tiempo, sino que lleguen durante el período entre una verificación y otra por parte de la CPU, la cual puede estar postergada en el tiempo si las interrupciones están deshabilitadas.

El mecanismo de prioridades puede adoptar distintas estrategias: prioridad fija, prioridad configurable o sin prioridad.

Cuando la prioridad es fija siempre será atendida primero la solicitud que provenga de una línea de pedido que tenga mayor jerarquía. Normalmente se utiliza la numeración de las entradas para fijar su prioridad.

Cuando la prioridad es configurable, la misma se puede cambiar en función de las condiciones del sistema en general.

Cuando el sistema es sin prioridad debe implementar un sistema de selección de la solicitud a atender que asegure la equidad en selección de las distintas entradas.

El mecanismo de prioridades puede estar implementado por hardware o por software. Cuando es por hardware se puede realizar a nivel de la CPU (si tiene múltiples entradas de interrupción, ya sean directas o codificadas) ó a nivel del controlador de interrupciones. Cuando es por software el mecanismo se implementa como un algoritmo en la rutina de atención a la interrupción (notemos que esta vía es la única para el caso de CPUs con una única entrada INT y sin controlador de interrupciones). El algoritmo puede implementar cualquiera de las estrategias vistas, mediante un apropiado recorrido de los controladores de E/S para averiguar cuál fue el que interrumpió, como ser:

- recorrido lineal: siempre comenzando por el mismo y con un orden pre-establecido (prioridad fija)
- recorrido programable: utilizando una tabla que establece el orden a seguir (prioridad configurable)
- recorrido "round-robin": comenzando cada vez en el siguiente al último atendido, en forma circular.

#### 16.8.2 Interrupción de Interrupción

Suponiendo que las interrupciones no están enmascaradas durante la ejecución de la rutina de interrupción (recordar que para que esto ocurra la rutina debe explícitamente ejecutar la instrucción que desenmascara las interrupciones) y ocurre un pedido de interrupción, la atención o no de dicha solicitud dependerá del esquema de jerarquías/prioridades que tenga implementada la CPU y/o el controlador de interrupciones.

Como regla general sólo se aceptará una interrupción de un nivel igual o superior (en algunas arquitecturas puede ser solamente si es superior en sentido estricto) al de la interrupción que está siendo actualmente atendida.

Para esto el mecanismo de interrupciones mantiene en algún registro el "nivel actual de interrupción" que refleja la prioridad de la interrupción que está siendo servida. Al ocurrir una nueva solicitud, se compara el nivel de la interrupción asociado al nuevo pedido con el actual y sólo se procede si es mayor (o, en algunos esquemas, mayor o igual) al actual. Ese valor es actualizado al momento de invocar la rutina de interrupción.

Las distintas propuestas arquitectónicas resuelven esto de distintas formas. La

<!-- Nota 16, p. 14 -->

propuesta Intel lo hace en el controlador de interrupciones a través del registro ISR (In Service Register), mientras que SPARC lo hace en el procesador a través de los bits de PIL (Processor Interrupt Level) del registro PS (Processor Status).

### 16.9 Rutinas de Interrupción

#### 16.9.1 Preservación del Contexto

Las rutinas de interrupción (también denominadas de servicio a la interrupción ó de atención a la interrupción) son la pieza de código que se ejecuta como resultado del mecanismo que desencadena la CPU al procesar un pedido de interrupción.

Como esta pieza de código se ejecuta en forma asincrónica a la ejecución del programa que es interrumpido y sin conocimiento de parte de éste, hay que tener ciertas precauciones al escribir este tipo de rutinas.

La consideración fundamental es que las rutinas de interrupción deben preservar el contexto del programa interrumpido.

Se entiende por contexto de un programa a su estado completo, el cual incluye todas sus variables y estructuras de memoria, incluyendo las que están almacenadas en forma transitoria en los registros de la CPU y alcanzando al valor de los registros especiales de la misma, en particular el registro de banderas o bits de condición (los bits Z, N, C y V).

Parte de este contexto es salvado por el hardware quien, además del puntero de instrucción, en algunas arquitecturas salva el registro de estado del procesador (o registro de banderas o flags) como es el caso de Intel x86. Pero el resto debe ser salvado (o no alterado) por la propia rutina de interrupción, con las consideraciones correspondientes a dos situaciones distintas: no es lo mismo si la máquina es no dedicada que si es dedicada.

##### 16.9.1.1 Máquina No Dedicada

En este caso en la máquina donde se ejecuta la rutina de interrupción existen múltiples programas en ejecución, con distintos propósitos, los cuales han sido programados por distintos equipos de programadores, sin coordinación alguna.

En este caso hay que respetar a rajatabla la regla que la rutina de interrupción no puede modificar ninguna parte del contexto del programa interrumpido y si requiere del uso de algún registro de la CPU (cosa harto probable) deberá previamente salvarlo. Los lugares y procedimientos para hacerlo dependerán del tipo de arquitectura (stack, array de memoria local, etc).

##### 16.9.1.2 Máquina Dedicada

En este caso la máquina está completamente dedicada a una función específica y todos los programas y rutinas que en ella se ejecutan están desarrollados por el mismo equipo de programadores o por equipos fuertemente coordinados.

En este caso los equipos de programadores pueden establecer reglas de uso de los recursos compartidos del sistema (típicamente los registros de la CPU) de forma que se evite la necesidad de tener que salvarlos en la rutina de interrupción e incluso puede existir la necesidad de que la rutina de interrupción modifique alguna variable del programa interrumpido (típicamente el programa principal) de forma de alertarlo de alguna condición ocurrida en la E/S y comunicada por este mecanismo.

<!-- Nota 16, p. 15 -->

#### 16.9.2 Estrategias de Programación

Para programar sistemas que contengan rutinas de interrupción existen multiplicidad de estrategias y estilos. Normalmente constarán de un programa principal y una o más rutinas de interrupción asociadas a los dispositivos de E/S que deben ser considerados por el sistema.

Se pueden distinguir los siguientes casos en cuanto a la decisión de dónde colocar la lógica del sistema (la parte del código que implementa el núcleo de su comportamiento):

- toda la lógica del sistema se implementa en el programa principal y las rutinas de interrupción solamente modifican banderas indicando que se ejecutaron.
- toda la lógica se implementa en las rutinas de interrupción y el programa principal o bien está en loop infinito (máquina dedicada) o bien instala e inicializa las rutinas de interrupción y termina (máquina no dedicada).
- la lógica se implementa en parte en el programa principal y en parte en las rutinas de interrupción.

No hay una regla general que indique cuál de las estrategias es la más apropiada. Quizás lo que sí se pueda decir es que conviene alguno de los casos extremos, porque la distribución de la lógica entre el programa principal y las rutinas vuelve bastante engorroso el análisis y la depuración (debug) del código resultante.

En particular la estrategia de poner toda la lógica en el programa principal es la que permite mayor facilidad a la hora de las tareas de depuración (aunque no implica necesariamente que el código resultante sea el más sencillo siempre).

También se debe tener en cuenta que en las máquinas no dedicadas no se debe dejar en loop infinito un programa (porque lleva el consumo de CPU al 100% en forma permanente, lo que no es adecuado en un ambiente multitarea / multiusuario). Por lo tanto en este caso la estrategia apropiada es la de implementar la lógica totalmente en las rutinas de interrupción.

La otra consideración a tener en cuenta es cómo implementar técnicas de polling (para controladores sin capacidad de interrumpir) en sistemas con interrupciones. En este sentido hay dos formas posibles:

- se dispone de un timer (reloj) que genera una interrupción periódica y en la rutina de atención asociada se realiza la consulta al controlador de E/S. Esta variante tiene la característica de poseer cierto retardo de reacción frente a un cambio en la E/S, ya que depende del período del timer, porque éste determinará cada cuánto tiempo, como máximo, se producirá una interrupción.
- se realiza el "polling" en el programa principal. Es de notar que esta variante es la que asegura que la reacción frente a un cambio en la E/S sea instantánea.


::: docente
**Dedicada o no dedicada en la práctica** (Práctico 2020, Práctico 9, 00:45:26–01:00:29). En una máquina no dedicada "antes de este código se ejecutó otra cosa" (por ejemplo, el sistema operativo), así que no se sabe si las interrupciones están habilitadas: hay que llamar a `disable()` antes de instalar las rutinas. En una dedicada la CPU arranca deshabilitada y el `disable()` no es imprescindible, pero el `enable()` sí. Si la máquina no es dedicada, la lógica tiene que ir sí o sí en las rutinas.
:::

::: docente
**La bandera para "reactivar" una interrupción de salida** (Teórico 2022, clase 18, 02:06:30–02:11:30). En el ejemplo de un canal de comunicaciones, la rutina de salida se invoca cuando el controlador terminó de transmitir. Si en ese momento no había nada para transmitir, nadie la va a volver a invocar. La solución "sencilla, no rebuscada" es una **bandera**: la rutina de salida la pone en verdadero cuando no transmitió; la rutina de entrada, que sí se ejecuta cada vez que llegan datos, después de encolar un dato mira la bandera y, si está en verdadero, inicia ella la transmisión y la pone en falso.
:::

::: libro
**CS:APP (3.ª ed.), sec. 8.1.2, p. 762, Fig. 8.4.** Bryant y O'Hallaron llaman *excepciones* a todos estos cambios del flujo de control y distinguen cuatro clases: las **interrupciones** son **asincrónicas**, causadas por señales de dispositivos de E/S externos al procesador, y siempre vuelven a la instrucción siguiente; las *traps*, *faults* y *aborts* son **sincrónicas**, porque las provoca la instrucción que se está ejecutando. Coincide con la definición de 16.3 (evento externo, asincrónico, fuera del control del programa). Una *trap* es lo que en el 8086 hace la instrucción `INT n`.
:::

## Interrupciones en el 8086

### Vector de interrupciones

El vector de interrupciones ocupa las direcciones absolutas **0 a 1023** (00000h–003FFh): **256 entradas de 4 bytes**. La entrada n está en la dirección **4·n**: primero el **desplazamiento** (2 bytes, se carga en IP) y después el **segmento** (2 bytes, se carga en CS). [N8086-3; OF-P10, 00:45:19–00:50:23]

| n | Dirección del desplazamiento | Dirección del segmento |
|---:|---:|---:|
| 8 | 4·8 = 32 | 34 |
| 9 | 36 | 38 |
| 40 | 4·40 = 160 | 162 |
| n | 4·n | 4·n + 2 |

: Cálculo de la entrada del vector. Los números 8 y 40 son los del examen de febrero de 2026.

### Instrucciones que se usan

| Instrucción | Qué hace (cartilla del curso) |
|---|---|
| `INT n` | `PUSHF`, `PUSH CS`, `PUSH IP`; `CS:IP = Mem[n·4]`; pone **I = 0** y **T = 0** |
| `IRET` | `POP IP`, `POP CS`, `POPF` (restaura todas las banderas, incluida IF) |
| `CLI` / `STI` | IF = 0 / IF = 1 (`disable()` / `enable()`) |
| `IN AL, DX` · `IN AX, DX` | lee un byte o una palabra del puerto cuya dirección está en DX |
| `OUT DX, AL` · `OUT DX, AX` | escribe un byte o una palabra en el puerto DX |
| `PUSHF` / `POPF` | apila y desapila FLAGS |

: Instrucciones de interrupciones y E/S del 8086 [CART; N8086-3]. Una interrupción de hardware hace lo mismo que `INT n`, con el n que pone el 8259 en el bus.

Con `IN` y `OUT` la dirección del puerto se pone en **DX** (también existe la forma con dirección inmediata de 8 bits, `IN AL, 2Ch`). En los problemas los puertos tienen nombres simbólicos, así que conviene usar siempre DX.

### Variables con `CS:`

::: docente
**Por qué las rutinas usan `CS:[variable]`.** Cuando empieza la rutina de interrupción, lo único que se sabe con certeza es el valor de **CS**, porque lo cargó el vector. DS puede haberlo cambiado el programa interrumpido. Si se acuerda que DS y CS apuntan a la misma región cuando se cargó el programa, se accede a las variables prefijando CS (por ejemplo `INC WORD PTR CS:[tics]`) y eso funciona aunque alguien haya modificado DS. [OF-P10, 00:35:18–00:40:17; P10, pregunta e]
:::

### Instalar una rutina

```asm
        CLI                                   ; disable(): nadie interrumpe a mitad de la instalación
        XOR  AX, AX                           ; AX = 0
        MOV  ES, AX                           ; ES apunta al segmento 0, donde está el vector
        MOV  WORD PTR ES:[4*N], OFFSET rutina  ; desplazamiento de la rutina en la entrada N
        MOV  WORD PTR ES:[4*N+2], SEGMENT rutina ; segmento de la rutina
        STI                                   ; enable()
```

Esta es la forma de las soluciones oficiales y de la presentación del Práctico 10 [E2602; PP10]. `OFFSET` y `SEGMENT` son los operadores del ensamblador del curso. Si la letra da la dirección física de la rutina (Práctico 10, ej. 1 B), hay que partirla en segmento y desplazamiento: por ejemplo, la dirección 0x41024 puede escribirse como segmento 0x4102 y desplazamiento 0x0004.

::: ojo
**Errores frecuentes al compilar rutinas de interrupción**

- Terminar con `RET` en lugar de `IRET`.
- Usar registros sin salvarlos en máquina no dedicada (también AX y DX "solo para un `OUT`").
- Acceder a variables con DS en lugar de CS.
- Escribir la entrada del vector en `ES:[n]` en lugar de `ES:[4·n]`, o invertir el desplazamiento y el segmento.
- Instalar con las interrupciones habilitadas.
- En `IN`/`OUT`, olvidar que la dirección va en DX y el dato en AL (byte) o AX (palabra).
:::

## Método

::: metodo
**De la letra a la solución en C**

1. **Inventario de E/S.** Hacer una tabla con cada puerto: nombre, si es de lectura o escritura, tamaño, qué significa cada bit y si se borra al leerlo. Hacer otra tabla con cada interrupción: nombre de la rutina, cuándo ocurre y, si se va a compilar, su número.
2. **¿Dedicada o no?** Lo dice la letra. Si no lo dice, conviene poner toda la lógica en las rutinas, porque esa solución vale en los dos casos.
3. **Máquina de estados.** Dibujar los estados (por ejemplo LIBRE, COBRANDO, ENTREGA) y, para cada interrupción, qué hace en cada estado. Los eventos que la letra manda ignorar también son transiciones: se quedan en el mismo estado.
4. **Tiempo.** Cada plazo se cuenta en *ticks* del timer: ticks = plazo × frecuencia. Por ejemplo, 20 ms a 1 kHz son 20 ticks; 5 min a 1 Hz son 300 ticks; 250 ms a 400 kHz son 100.000 ticks, que no entran en 16 bits. El contador se **reinicia** en el evento desde el que se mide el plazo.
5. **Variables globales.** Una variable `estado`, los contadores y los *buffers*, con el tipo más chico que alcance. Si un contador crece sin límite, hay que saturarlo para que no dé la vuelta (desborde).
6. **`main`.** `disable()`, instalar las rutinas, inicializar las salidas (apagar displays y motores), `enable()`. Si la máquina es dedicada, terminar en `while (1)`; si no, retornar.
7. **Rutinas.** Leer cada puerto una sola vez en una variable local; usar máscaras para los bits; hacer el `switch` sobre el estado; escribir las salidas con `out`.
8. **Repasar contra la letra.** Revisar cada frase de la letra y marcar dónde quedó resuelta. Revisar especialmente los casos borde: llega un evento en un estado inesperado, un contador llega justo al límite, un valor es 0.
:::

::: metodo
**Del C al 8086**

1. Definir los datos con `db` (byte) y `dw` (palabra), por ejemplo `mensaje db 16 dup(0)`.
2. Escribir `main` con el patrón de instalación (`CLI`, `ES = 0`, vector en `4·n`, `STI`).
3. Cada rutina: `PUSH` de los registros que usa (en el orden en que después se desapilan al revés), cuerpo con variables `CS:[...]`, `POP` y `IRET`.
4. `in(P)` se traduce como `MOV DX, P` seguido de `IN AL, DX`. `out(P, v)` se traduce como `MOV DX, P`, `MOV AL, v` y `OUT DX, AL`.
5. `if`/`else` se traducen con `CMP` y saltos; para valores sin signo se usan `JA`/`JB` y para valores con signo `JG`/`JL`.
:::


## Ejercicios resueltos: problemas

Primero van las tres consignas. Conviene intentarlas antes de leer las soluciones de la sección siguiente.

### Consignas

::: {.consigna etiqueta="Ejercicio 1 · Examen 11/02/2026, Problema 1"}
Se desea construir un receptor de mensajes sincronizados por tiempo. En este sistema, solo se aceptan mensajes donde cada byte se recibe en una cierta ventana de tiempo.

El mensaje se lee en el puerto de entrada/salida de solo lectura `MENSAJE_ENTRADA`. Cada vez que hay un nuevo byte disponible para ser leído, se dispara la interrupción `nuevoByte()`. El contenido del puerto es eliminado una vez leído.

Los mensajes están formados por tiras de 16 bytes. Una vez recibido el primero, cada byte debe llegar como máximo 20ms más tarde. Si se excede ese límite, el mensaje recibido hasta el momento debe ser descartado, incluyendo el byte que llegó tarde.

Una vez recibidos los 16 bytes del mensaje. Estos se deben escribir en los puertos entrada/salida de solo escritura de 1 byte que se encuentran en las direcciones desde `MENSAJE_SALIDA` hasta `MENSAJE_SALIDA + 15`.

Se dispone de un timer con frecuencia de 1KHz que interrumpe invocando la rutina `tiempo()`.

Se pide:

a) Implementar todas las rutinas necesarias para resolver el problema, sabiendo que la máquina no está dedicada a la tarea.

b) Compilar a 8086 todas las rutinas de la parte anterior, sabiendo que la interrupción del timer es la número 8 y la interrupción nuevoByte es la número 40.

[Letra textual: `solExAC202602.pdf`, págs. 1–2.]{.origen}
:::

::: {.consigna etiqueta="Ejercicio 2 · Examen 23/07/2026, Problema 1"}
Se propone la programación de una máquina expendedora (SnackArk) […]. El usuario elige el producto que desea comprar y presiona el botón confirmar. Al confirmar aparece en el display el monto total a pagar. A partir de este momento, el sistema acepta monedas como pago. La máquina mantiene actualizado en el display el monto restante para completar el pago. Durante el proceso de pago, el usuario puede presionar el botón cancelar. Al cancelar la máquina devuelve todas las monedas ingresadas y vuelve al estado inicial. Asimismo, si se ingresan monedas cuando no se está en etapa de pago, deben devolverse inmediatamente.

Cuando el monto ingresado alcanza o supera el precio del producto, la máquina acepta la compra. La máquina no entrega cambio. Luego de aceptar la compra, las monedas son transferidas a la caja permanente de la máquina. Se utiliza un mecanismo de entrega que debe hacer girar durante 5 segundos un cilindro asociado al producto seleccionado. Si la máquina permanece en proceso de pago durante más de 5 minutos sin recibir monedas, la compra se cancela automáticamente y las monedas ingresadas pasan a la caja de la máquina.

Aspectos de interacción con entrada/salida:

- Cuando se presiona el botón confirmar se genera una interrupción atendida por el manejador `confirmar()`. De igual forma para el botón cancelar se genera la interrupción `cancelar()`.
- Cada vez que se introduce una moneda se genera una interrupción `moneda()` y en el puerto de solo lectura `VALOR_MONEDA` de 8 bits se indica el valor de la moneda ingresada en binario. El costo de todos los productos (salen todos lo mismo) está dado por la constante `COSTO_PROD`.
- Se cuenta con un puerto de entrada/salida de solo lectura `PRODUCTO` de 8 bits utilizado para indicar el número del producto seleccionado por el usuario. Los productos están numerados del 1 al 255, no hay producto cero. El número de producto es válido inmediatamente después de que se recibe la interrupción `confirmar()` y se borra luego de leído.
- El puerto de entrada/salida de solo escritura `CTRL_CILINDRO` de 8 bits contiene el número del cilindro que debe accionarse. El valor 0 detiene todos los cilindros, en otros caso indica el número del cilindro a girar para dispensar el producto solicitado.
- El bit 0 del puerto de entrada/salida de solo escritura `CTRL_MONEDA` de 8 bits controla el mecanismo de monedas (0 guarda, 1 devuelve las monedas). Los bits 7..1 están reservados.
- Se cuenta con un puerto de entrada/salida de solo escritura `DISPLAY` de 8 bits, en el cual se coloca el monto restante expresado en binario.

Nota: el reloj del sistema tiene una frecuencia de 1Hz e invoca el manejador `reloj()`.

[Letra: `solExAC202607.pdf`, pág. 2; se omite la primera frase de contexto. La letra extraída no tiene un apartado "Se pide"; la solución oficial implementa las rutinas en C.]{.origen}
:::

::: {.consigna etiqueta="Ejercicio 3 · Examen 23/07/2025, Problema 2"}
La empresa El Chinchulín Alegre adquirió una nueva balanza de altas prestaciones para pesar sus productos. Se desea construir un controlador de display para desplegar el peso leído.

La balanza envía constantemente la información de su estado al controlador. Cada vez que un byte está disponible para ser leído en el puerto de E/S de solo lectura en la dirección `BALANZA` se invoca la interrupción `datoBalanza()`.

El formato del mensaje enviado por la balanza es: `STX | byte Estado | 5 bytes Peso Medido | 5 bytes Peso Tara | ETX`. El mensaje comienza con el carácter STX (código 0x02) y finaliza con el ETX (código 0x03). Contiene 1 byte de estado, 5 bytes para indicar el peso medido y otros 5 bytes para el peso de la tara.

Los 5 dígitos del peso y del peso de la tara están codificados en ASCII. Es válido considerar que el peso de la tara siempre será menor que el peso medido. El dígito más significativo es el último en ser recibido.

Byte Estado: e0 no se usa; e1: 0 = signo positivo, 1 = negativo; e2: 1 = fuera de rango; e3: 1 = movimiento; e4–e7 = 0. Se considera una lectura errónea si se produjo un movimiento al pesar, o si el peso está fuera de rango o si se indica peso negativo (situaciones indicadas por los bits e1, e2 y e3).

La pantalla se actualiza siempre con el peso neto cada vez que se produce una lectura sin error. El peso neto se calcula restando el peso de la tara del peso medido.

La pantalla está compuesta por 5 displays de 7 segmentos. Para actualizarlos se utilizan los bytes de E/S de solo escritura en las direcciones `PESO_NETO + n`, con n = [0..4], el dígito más significativo se escribe en la dirección `PESO_NETO + 4`. El bit más significativo de cada registro `PESO_NETO` enciende el display (un 1 enciende el display) y los siguientes 7 bits muestran el número en el display de 7 segmentos. Se debe encender únicamente los dígitos significativos. Ejemplo: si el peso neto resulta 00354, los primeros dos displays deben apagarse y encenderse los siguientes 3 con los números 354.

El display debe permanecer apagado mientras no se reciban datos válidos. Si el peso neto es 0 se debe mostrar un único 0.

Se dispone de la función `char digito7Segmentos(int digito)`, que convierte un dígito decimal a su correspondiente representación en 7 segmentos.

Se pide: escribir en lenguaje C, todas las rutinas necesarias para implementar el controlador del display sabiendo que la máquina NO está dedicada a la tarea. Se debe validar el formato del mensaje descartando el mensaje si no es correcto.

[Letra: `solExAC202507.pdf`, págs. 2–3; el formato del mensaje y la tabla del byte Estado se pasaron a texto.]{.origen}
:::

### Soluciones

Las tres soluciones en C se compilaron con gcc y se probaron contra secuencias de eventos simuladas (`Proyecto/Verificaciones/V6_01_ES_Interrupciones/verif_01.c`, todas las pruebas pasan). El código 8086 del ejercicio 1 se revisó instrucción por instrucción, pero **no se ejecutó en un simulador**.

#### Ejercicio 1: receptor de mensajes (febrero 2026)

**Análisis.**

- **Inventario:** `MENSAJE_ENTRADA` es de lectura y se borra al leerlo; `MENSAJE_SALIDA … +15` son de escritura; las interrupciones son `nuevoByte` (40) y `tiempo` (8, a 1 kHz, o sea un tic por milisegundo).
- **Tipo de máquina:** no dedicada, así que toda la lógica va en las rutinas y `main` instala y retorna.
- **Estado:** cuántos bytes llegaron (`bytesRecibidos`) y cuántos milisegundos pasaron desde el último byte (`tics`). `tics` se **satura en 20** para que no desborde mientras no llegan bytes.

::: {.solucion etiqueta="Solución oficial (C), con dos erratas corregidas"}
```c
char mensaje[16];                      // buffer del mensaje en curso
char bytesRecibidos = 0;               // cuántos bytes válidos van
short tics = 0;                        // ms desde el último byte (saturado en 20)

void main() {
    disable();                         // máquina no dedicada: no sé cómo están
    // instalar tiempo() en la entrada 8 y nuevoByte() en la 40
    enable();
}                                      // retorna: la lógica está en las rutinas

void interrupt tiempo() {
    tics++;                            // un tic = 1 ms
    if (tics > 20)
        tics = 20;                     // saturar: evita el desborde
}

void interrupt nuevoByte() {
    char byte = IN(MENSAJE_ENTRADA);   // leer una sola vez: el puerto se borra
    if (bytesRecibidos > 0 && tics >= 20) {
        bytesRecibidos = 0;            // llegó tarde: descarto todo, incluido este byte
    } else {
        mensaje[bytesRecibidos] = byte;
        bytesRecibidos++;
        if (bytesRecibidos == 16) {    // mensaje completo
            bytesRecibidos = 0;
            for (short i = 0; i < 16; i++)
                OUT(MENSAJE_SALIDA + i, mensaje[i]);
        }
    }
    tics = 0;                          // el plazo se mide desde este byte
}
```
:::

Erratas de la solución publicada: `interupt` por `interrupt` en `nuevoByte`, y el comentario "instalar interrupciones" sin decir en qué entradas. La lógica es la de la oficial. La condición `bytesRecibidos > 0` hace que el **primer** byte de un mensaje se acepte aunque haya pasado mucho tiempo.

**Sobre el límite.** Con un timer de 1 kHz no se puede medir "exactamente" 20 ms: si `tics` vale 20, pasaron entre 20 y 21 ms desde el último byte. La oficial considera tarde un byte con `tics >= 20`. Es una decisión razonable que conviene **escribir como hipótesis** en el examen.

::: {.solucion etiqueta="Solución oficial (8086), con erratas corregidas"}
```asm
mensaje        db 16 dup(0)              ; char mensaje[16]
bytesRecibidos db 0                      ; char
tics           dw 0                      ; short

PROC main
     CLI                                 ; disable()
     XOR BX, BX
     MOV ES, BX                          ; ES = 0: segmento del vector
     MOV WORD PTR ES:[32], OFFSET tiempo     ; 4*8 = 32: desplazamiento
     MOV WORD PTR ES:[34], SEGMENT tiempo    ; 4*8+2: segmento
     MOV WORD PTR ES:[160], OFFSET nuevoByte ; 4*40 = 160
     MOV WORD PTR ES:[162], SEGMENT nuevoByte
     STI                                 ; enable()
     RET                                 ; no dedicada: termina
ENDP

PROC FAR tiempo
     INC WORD PTR CS:[tics]              ; no usa registros: nada que salvar
     CMP WORD PTR CS:[tics], 20
     JLE finTiempo
     MOV WORD PTR CS:[tics], 20          ; saturar en 20
finTiempo:
     IRET                                ; restaura FLAGS, CS e IP
ENDP

PROC FAR nuevoByte
     PUSH AX                             ; salvar todo lo que se toca
     PUSH DX
     PUSH BX
     MOV DX, MENSAJE_ENTRADA
     IN  AL, DX                          ; byte = IN(MENSAJE_ENTRADA)
     CMP BYTE PTR CS:[bytesRecibidos], 0
     JE  guardar                         ; primer byte: siempre se acepta
     CMP WORD PTR CS:[tics], 20
     JL  guardar                         ; a tiempo
     MOV BYTE PTR CS:[bytesRecibidos], 0 ; tarde: descartar
     JMP finNuevoByte
guardar:
     XOR BX, BX
     MOV BL, CS:[bytesRecibidos]         ; BX = índice
     MOV CS:[mensaje + BX], AL
     INC BYTE PTR CS:[bytesRecibidos]
     CMP BYTE PTR CS:[bytesRecibidos], 16
     JNE finNuevoByte
     MOV BYTE PTR CS:[bytesRecibidos], 0
     XOR BX, BX                          ; i = 0
     MOV DX, MENSAJE_SALIDA
copiar:
     CMP BX, 16
     JE  finNuevoByte
     MOV AL, CS:[mensaje + BX]
     OUT DX, AL                          ; OUT(MENSAJE_SALIDA + i, mensaje[i])
     INC DX
     INC BX
     JMP copiar
finNuevoByte:
     MOV WORD PTR CS:[tics], 0           ; tics = 0
     POP BX                              ; orden inverso a los PUSH
     POP DX
     POP AX
     IRET
ENDP
```
:::

Correcciones respecto de la publicada: la definición `mensaje db 0 dup(16)` reserva un solo byte con el valor 16 sin inicializar como se quería (lo correcto es `16 dup(0)`); sobraba una coma en `IN AL, DX,`. Además, las etiquetas `else` y `for` se renombraron a `guardar` y `copiar` para no confundirlas con palabras de C. `tiempo` no salva registros porque no usa ninguno y las banderas que modifica las restaura `IRET`.

#### Ejercicio 2: máquina expendedora (julio 2026)

**Análisis.**

- **Estados:** LIBRE (esperando que confirmen), COBRANDO (aceptando monedas) y ENTREGA (el cilindro gira 5 s).
- **Timer:** 1 Hz, así que 5 min son 300 ticks y 5 s son 5 ticks. El contador se reinicia al confirmar y con cada moneda, porque los 5 minutos se cuentan "sin recibir monedas". Al pasar a ENTREGA vale 0, porque la moneda que completa el pago lo acaba de reiniciar.
- **Tipo de máquina:** la letra no dice si es dedicada, así que toda la lógica va en las rutinas.

```{.mermaid #fig-expendedora caption="Máquina de estados de la expendedora (solución propia a partir de la letra de julio de 2026). Cada transición indica el evento y las salidas."}
stateDiagram-v2
  direction TB
  [*] --> LIBRE
  LIBRE --> COBRANDO: confirmar / DISPLAY=COSTO, ticks=0
  LIBRE --> LIBRE: moneda / devolver
  COBRANDO --> COBRANDO: moneda < saldo / saldo -= valor
  COBRANDO --> ENTREGA: moneda >= saldo / guardar, CILINDRO=producto
  COBRANDO --> LIBRE: cancelar / devolver
  COBRANDO --> LIBRE: 300 ticks / guardar
  ENTREGA --> ENTREGA: moneda / devolver
  ENTREGA --> LIBRE: 5 ticks / CILINDRO=0
```

::: {.solucion etiqueta="Solución propia (C), basada en la oficial y corregida"}
```c
#define LIBRE    0
#define COBRANDO 1
#define ENTREGA  2
#define GUARDAR  0                     // bit 0 de CTRL_MONEDA
#define DEVOLVER 1
#define T_5MIN   300                   // ticks de 1 s
#define T_5SEG   5

unsigned char estado = LIBRE;
unsigned char saldo;                   // monto restante (el display es de 8 bits)
unsigned char producto;
unsigned short ticks;

void main() {
    disable();
    OUT(DISPLAY, 0);
    OUT(CTRL_CILINDRO, 0);             // todos los cilindros detenidos
    // instalar confirmar(), cancelar(), moneda() y reloj()
    enable();
    // si la máquina fuera dedicada: while (1);
}

void interrupt confirmar() {
    if (estado == LIBRE) {             // en otro estado se ignora
        producto = IN(PRODUCTO);       // válido ahora; se borra al leerlo
        saldo = COSTO_PROD;
        OUT(DISPLAY, saldo);
        ticks = 0;
        estado = COBRANDO;
    }
}

void interrupt cancelar() {
    if (estado == COBRANDO) {
        OUT(CTRL_MONEDA, DEVOLVER);    // devuelve todo lo ingresado
        OUT(DISPLAY, 0);
        estado = LIBRE;
    }
}

void interrupt moneda() {
    unsigned char valor = IN(VALOR_MONEDA);
    if (estado == COBRANDO) {
        ticks = 0;                     // los 5 min son "sin recibir monedas"
        if (valor >= saldo) {          // alcanza o supera: sin cambio
            saldo = 0;
            OUT(DISPLAY, 0);
            OUT(CTRL_MONEDA, GUARDAR); // a la caja permanente
            OUT(CTRL_CILINDRO, producto);
            estado = ENTREGA;          // ticks ya vale 0
        } else {
            saldo = saldo - valor;
            OUT(DISPLAY, saldo);
        }
    } else {
        OUT(CTRL_MONEDA, DEVOLVER);    // fuera de la etapa de pago
    }
}

void interrupt reloj() {
    if (estado == LIBRE) return;       // nada que medir
    ticks++;
    if (estado == COBRANDO && ticks >= T_5MIN) {
        OUT(CTRL_MONEDA, GUARDAR);     // las monedas pasan a la caja
        OUT(DISPLAY, 0);
        estado = LIBRE;
    } else if (estado == ENTREGA && ticks >= T_5SEG) {
        OUT(CTRL_CILINDRO, 0);
        estado = LIBRE;
    }
}
```
:::

La solución oficial (`solExAC202607.pdf`, págs. 8–9) tiene la misma estructura de estados, pero conviene no copiarla tal cual porque tiene errores:

- usa los puertos `CAJA` y `CILINDRO`, que no existen en la letra (son `CTRL_MONEDA` y `CTRL_CILINDRO`);
- escribe `if estado = LIBRE`, que es una asignación y no una comparación;
- incrementa `tick` pero compara `ticks`;
- vuelve a un estado `INICIAL` que no está definido;
- usa `moneda` como variable dentro de la rutina `moneda()`;
- declara `saldo` como `char` con signo.

En la versión de arriba, además, `reloj()` no cuenta en LIBRE para que `ticks` no desborde.

#### Ejercicio 3: balanza (julio 2025)

**Análisis.** Es un **parser de protocolo**: los estados indican qué parte del mensaje se espera. La validación es triple: el mensaje tiene que terminar en ETX, el byte Estado no puede tener encendidos los bits e1, e2 o e3 (máscara `0x0E` = 0000 1110), y los dígitos tienen que ser ASCII entre `'0'` y `'9'`. Como el dígito más significativo llega último, el número se arma recorriendo el arreglo de atrás para adelante: `x = x·10 + (c − '0')`.

```{.mermaid #fig-balanza caption="Estados del receptor de la balanza (solución oficial). Cualquier error devuelve a ESPERO_STX sin tocar el display."}
stateDiagram-v2
  direction TB
  [*] --> ESPERO_STX
  ESPERO_STX --> ESPERO_ESTADO: 0x02
  ESPERO_STX --> ESPERO_STX: otro byte
  ESPERO_ESTADO --> ESPERO_PESO: byte Estado
  ESPERO_PESO --> ESPERO_TARA: 5.º byte
  ESPERO_TARA --> ESPERO_ETX: 5.º byte
  ESPERO_ETX --> ESPERO_STX: 0x03 y válido / actualizar display
  ESPERO_ETX --> ESPERO_STX: error / descartar
```

::: {.solucion etiqueta="Solución oficial (C), corregida"}
```c
#define ESPERO_STX    1
#define ESPERO_ESTADO 2
#define ESPERO_PESO   3
#define ESPERO_TARA   4
#define ESPERO_ETX    5
#define STX 0x02
#define ETX 0x03
#define ERROR_ESTADO 0x0E              // bits e1 (negativo), e2 (rango), e3 (movimiento)

unsigned char estado = ESPERO_STX;
unsigned char byteEstado, cant;
char peso[5], tara[5];                 // [4] es el dígito más significativo

void main() {
    disable();
    for (int n = 0; n < 5; n++)
        OUT(PESO_NETO + n, 0);         // display apagado hasta el primer dato válido
    // instalar datoBalanza()
    enable();
}                                      // no dedicada: retorna

int esDigito(char c) { return c >= '0' && c <= '9'; }

int valor(char v[5]) {                 // el más significativo llegó último
    int x = 0;
    for (int i = 4; i >= 0; i--)
        x = x * 10 + (v[i] - '0');
    return x;
}

void interrupt datoBalanza() {
    unsigned char b = IN(BALANZA);
    switch (estado) {
    case ESPERO_STX:
        if (b == STX) estado = ESPERO_ESTADO;
        break;
    case ESPERO_ESTADO:
        byteEstado = b; cant = 0; estado = ESPERO_PESO;
        break;
    case ESPERO_PESO:
        peso[cant++] = b;
        if (cant == 5) { cant = 0; estado = ESPERO_TARA; }
        break;
    case ESPERO_TARA:
        tara[cant++] = b;
        if (cant == 5) estado = ESPERO_ETX;
        break;
    case ESPERO_ETX:
        estado = ESPERO_STX;           // pase lo que pase, espero otro mensaje
        if (b != ETX || (byteEstado & ERROR_ESTADO)) break;
        for (int i = 0; i < 5; i++)
            if (!esDigito(peso[i]) || !esDigito(tara[i])) return;
        int neto = valor(peso) - valor(tara);   // tara < peso: neto >= 0
        for (int i = 0; i < 5; i++) {  // i = 0: dígito menos significativo
            int encendido = (neto != 0 || i == 0);  // un único 0 si neto == 0
            int d = neto % 10;
            neto = neto / 10;
            OUT(PESO_NETO + i, encendido ? (0x80 | digito7Segmentos(d)) : 0);
        }
        break;
    }
}
```
:::

Correcciones respecto de la publicada (`solExAC202507.pdf`, págs. 11–12):

- **El cálculo del peso está mal:** el bucle asigna `pesoBruto = (bytesPeso[i] – '0')` y después lo multiplica por 10, así que se queda solo con el último dígito por 10. Lo correcto es acumular `x = x*10 + dígito`.
- `encendido << 7 + digito7Segmentos(d)` se evalúa como `encendido << (7 + …)`, porque `+` tiene más precedencia que `<<`. Hay que escribir `(encendido << 7) | …`.
- Usa `bytesControl` y `PESO_LEIDO`, que no están declarados, en lugar de `byteControl` y `PESO_NETO`.
- El comentario dice "bits 2, 3 o 4", pero la máscara `0x0E` corresponde a los bits 1, 2 y 3.
- Falta apagar el display en `main` ("debe permanecer apagado mientras no se reciban datos válidos").

La validación de dígitos ASCII es un agregado propio a partir de "Se debe validar el formato del mensaje".

**Verificación.** Con peso `01234` (llega como `'4','3','2','1','0'`) y tara `00880`, el neto es 354: se encienden los displays 0, 1 y 2 con 4, 5 y 3, y los displays 3 y 4 quedan apagados. Con neto 0 se ve un único 0. Un mensaje con el bit e3 en 1 o sin ETX no cambia el display.



## Ejercicios resueltos: preguntas

### Ejercicio 16.A — Parcial 2019, Pregunta 3

::: consigna
Describa los pasos que realiza una CPU 8086 al recibir un pedido de interrupción.
:::

::: {.solucion etiqueta="Solución oficial"}
Un microprocesador 8086, al recibir un pedido de atención a la interrupción, realiza los siguientes pasos (en caso que las interrupciones estén habilitadas):

- Termina de ejecutar la instrucción actual (en realidad verifica la existencia del pedido al final de un ciclo de instrucción y antes de comenzar el siguiente).
- Obtiene el identificador de la interrupción suministrado por el dispositivo/controlador de interrupciones en el bus de datos, mediante la activación la señal INTA y realizando una lectura (el dispositivo/controlador de interrupciones coloca el identificador en el bus de datos en respuesta al INTA).
- Preserva las banderas del procesador y la dirección de la próxima instrucción a ejecutarse, salvando en el stack el valor actual de los registros FLAGS, CS e IP (en ese orden).
- Enmascara las interrupciones.
- Accede al vector de interrupciones utilizando el identificador como índice (realiza accesos a memoria, en las direcciones id_interrupt * 4 y id_interrupt * 4 + 2) para obtener el desplazamiento y segmento de la dirección de la primera instrucción de la rutina de servicio de la interrupción.
- Realiza un jump far a la dirección obtenida en el vector de interrupciones.
:::

La misma pregunta, con pocas variantes, aparece en el Examen de diciembre de 2011 (P2), marzo de 2015 (P1), diciembre de 2017 (P1), diciembre de 2023 (P2), el Parcial 2011 (P5 a), el 2.º parcial 2022 (P4) y el 2.º parcial 2026 (P4 b).

### Ejercicio 16.B — Parcial 2018, Pregunta 3

::: consigna
En una máquina 8086, en la dirección de memoria de 20 bits 0xA12C7 se encuentra la rutina que atiende la interrupción de identificador 16. Indique las direcciones de memoria relevantes del vector de interrupciones. Especifique el contenido que deben tener las direcciones de memoria para que el vector de interrupciones esté configurado correctamente.
:::

::: {.solucion etiqueta="Solución oficial"}
La dirección donde se encuentra la rutina se almacena en el vector de interrupciones en 4 bytes. La dirección más baja corresponde al desplazamiento de la rutina, mientras que la más alta corresponde al segmento. Como cada posición del vector ocupa 4 bytes, la interrupción de identificador 16 comienza en la dirección 64 = 0x40. Luego, la dirección absoluta 0xA12C7 se puede escribir como `0xA000:[0x12C7]`. Por lo tanto, en el vector de interrupciones se verá lo siguiente:

| Dirección | Contenido | Significado |
|---|---|---|
| 0x40 | C7 | parte baja del desplazamiento |
| 0x41 | 12 | parte alta del desplazamiento |
| 0x42 | 00 | parte baja del segmento |
| 0x43 | A0 | parte alta del segmento |
:::

**Comprobación:** 0xA000 × 16 + 0x12C7 = 0xA0000 + 0x12C7 = 0xA12C7, y 16 × 4 = 64 = 0x40. El par segmento:desplazamiento no es único (por ejemplo, 0xA12C:0x0007 también sirve); cualquier par que dé 0xA12C7 es correcto. Las palabras se guardan con el byte menos significativo primero (*little endian*).

### Ejercicio 16.C — Examen de febrero de 2024, Pregunta 4

::: consigna
Describa el potencial problema que aparece cuando se conectan varias señales de solicitud de interrupción de controladores de E/S a una misma entrada de pedido de interrupción de la CPU que detecta por flanco.
:::

::: {.solucion etiqueta="Solución oficial"}
Cuando tenemos varios controladores conectados en "paralelo" (mediante un OR cableado) a una entrada de pedido de interrupción que detecta por flanco el problema que aparece es que hay pedidos que no van a ser detectados y si no se elabora una estrategia apropiada en la rutina de atención a la interrupción se corre el riesgo de dejar bloqueado el sistema de detección.

Esto ocurre porque el controlador de E/S que solicita una interrupción subirá su salida de pedido de 0 a 1, y suponiendo que en ese momento no hay ningún otro controlador solicitando se generará un flanco en la entrada de pedido de interrupción y el pedido será detectado. Pero si otro controlador sube su salida para solicitar interrupción antes que el primero haya sido atendido (y por consiguiente bajado su salida a 0), al ser un OR entre las señales de pedido, la entrada de pedido de interrupción seguirá en 1 y ningún flanco habrá sido generado y por tanto para la CPU el segundo pedido no existe.

Si se abandonara la rutina de atención enseguida de atender al primero que solicitó, el segundo seguiría manteniendo en 1 la entrada de pedido y por tanto bloqueando la detección de todo nuevo pedido, ya que no se detectarían flancos.
:::

Para sumar puntos se puede agregar la solución vista en clase: recorrer los controladores hasta dar una vuelta completa sin encontrar pedidos (16.6.2).


## Para practicar

| Consigna | Dónde está | Solución |
|---|---|---|
| Examen 13/02/2025, Problema 2: letrero de LEDs con texto desplazable (timer de 400 kHz, teclado por interrupción) | `Pruebas_anteriores/…/2025/solExAC202502.pdf` | oficial, en el mismo PDF |
| Examen 15/12/2025, Problema 2: velocidad crucero con radar (máquina dedicada) | `…/2025/solExAC202512.pdf` | oficial, en el mismo PDF |
| Taller 9 (2026), Ejercicio 2: caminador Fit-Flop (máquina dedicada) | `Temario/12_Entrada_Salida_e_Interrupciones/taller09.pdf` | no está en el repo |
| Taller 10 (2026), Ejercicio 2: grúa de peluches, en C y 8086 (interrupciones 9 y 33) | `…/taller10.pdf` | no está en el repo |
| Práctico 9 (2026), Ejercicios 1–8 (teclado, bomba, prioridades, concentrador, iluminación, gas, caja fuerte) | `…/Letra-Interrupciones.pdf` | el Ej. 7 está resuelto en OpenFING (Práctico 2020, P9 ej. 1 y 7) |
| Práctico 10 (2026), preguntas teóricas y Ejercicios 0.1–5 (compilar a 8086) | `…/Practico10.pdf` | el Ej. 3 está resuelto en OpenFING (Práctico 2020, P10 ej. 3) |
| Ejercicio PropelLED | `…/Ejercicio PropelLED-letra.pdf` | `…/Ejercicio PropelLED.pdf` |
| Examen 22/02/2016 | `…/letlExAC201602.pdf` | solo letra |

: Problemas reales para practicar (ubicaciones según el índice por temas y las carpetas del repo).

**Preguntas teóricas típicas, con su respuesta corta.**

- *¿Qué contexto salva el 8086 al atender una interrupción?* (Taller 10, ej. 1 a). Salva FLAGS, CS e IP, en ese orden, en el stack; además pone IF y TF en 0.
- *¿Qué hace `IRET`?* (Taller 10, ej. 1 b). Desapila IP, CS y FLAGS. Al restaurar FLAGS vuelve a dejar IF como estaba.
- *¿Qué debe salvar el programador y cuándo no hace falta?* (Taller 10, ej. 1 c). Debe salvar todos los registros que modifique la rutina. No hace falta si la máquina es dedicada y el equipo acordó qué registros usa cada parte.
- *¿Qué pasa si llega una interrupción durante una rutina?* (Taller 10, ej. 1 d). Por defecto no se atiende, porque IF = 0, y queda pendiente hasta el `IRET`. Si la rutina ejecutó `STI`, se atiende si su prioridad es igual o mayor a la de la que se está atendiendo.
- *¿Dónde está el vector y para qué sirve?* (Práctico 10, a). Está en las direcciones 0 a 1023 y guarda, para cada número de interrupción, el segmento y el desplazamiento de su rutina.
- *¿Para qué sirve el controlador de interrupciones?* (Práctico 9, b). Permite conectar varios dispositivos que no implementan INTA a una única INT de la CPU. Al recibir INTA, pone en el bus el identificador configurado para cada IRQ y además maneja las prioridades.
- *¿Hay prioridad en daisy chain?* (Práctico 9, c). Sí, implícita: gana el controlador más cercano a la CPU en la cadena de INTA.


## Del catálogo

Todas las preguntas y problemas del tema en el catálogo de parciales y exámenes (`Material_Curso/Pruebas_anteriores/`), 59 en total. Las soluciones oficiales están en el mismo PDF de cada evaluación.

| Origen | Ítem | Arranque de la letra | Dónde está el método |
|--------|------|----------------------------|-----------|
| Parcial 2011 | Pregunta 5 | a) ¿Que sucede en el procesador Intel 8086 al detectarse una interrupción? b) Explique la difer… | 16.5 y 8086; ej. 16.A |
| Examen dic. 2011 | Pregunta 2 | Describa los pasos que debe seguir un procesador para atender interrupciones (ciclo de interrup… | 16.5 y 8086; ej. 16.A |
| Examen feb. 2012 | Problema 3 | La empresa EXECUTISEAT ha diseñado un nuevo sillón reclinable para el sector “Business Class” d… | Método y problemas resueltos |
| Examen jul. 2012 | Problema 2 | Se desea implementar el sistema de control de una máquina tragamonedas. Se considera una tragam… | Método y problemas resueltos |
| Examen dic. 2012 | Problema 1 | Se desea implementar para estas fiestas un sistema que encienda y apague luces de colores en la… | Método y problemas resueltos |
| Examen dic. 2012 | Problema 2 | A la empresa BAGAGGEIN se le ha encomendado diseñar el sub-sistema de control de las cintas tra… | Método y problemas resueltos |
| Examen feb. 2013 | Problema 1 | Los módulos de ultrasonido (MUS) utilizan un principio similar a los radares o sonares, los cua… | Método y problemas resueltos |
| Examen jul. 2013 | Pregunta 3 | Explique el propósito del vector de interrupciones.… | 16.5 y 8086 (vector); ej. 16.B |
| Parcial 2013 | Pregunta 4 | a) Describa el funcionamiento de la operación INT de Intel 8086. b) Describa el vector de inter… | 16.5 y 8086 (vector); ej. 16.B |
| Parcial 2013 | Pregunta 4 | a) Describa el funcionamiento de la operación INT de Intel 8086. b) Describa el vector de inter… | 16.5 y 8086 (vector); ej. 16.B |
| Examen dic. 2013 | Problema 1 | Un módulo de Laser Range Finder (LRF) es un dispositivo que utiliza un haz láser para determina… | Método y problemas resueltos |
| Examen feb. 2014 | Problema 1 | En un centro comercial se ha observado que rara vez se utiliza más de una escalera mecánica sim… | Método y problemas resueltos |
| Examen jul. 2014 | Problema 2 | La empresa Bitbeat decidió desarrollar una batería electrónica compacta, basándose en un proces… | Método y problemas resueltos |
| Examen dic. 2014 | Problema 1 | Se desea construir un cuadricóptero, el SantaCóptero, con su mecanismo de nivelación basado en… | Método y problemas resueltos |
| Examen mar. 2015 | Pregunta 1 | Describa el mecanismo de atención a interrupciones en un computador 8086 que dispone de control… | 16.5 y 8086; ej. 16.A |
| Examen jul. 2015 | Problema 1 | La cadena de supermercados Hipermercado Petit desea diseñar su propio sistema de guardabultos e… | Método y problemas resueltos |
| Examen dic. 2015 | Problema 1 | Con la cercanía del verano Cabañas Sécheresse desea instalar un tanque de agua en cada una de l… | Método y problemas resueltos |
| Examen feb. 2016 | Problema 1 | La empresa Poolsunheat nos ha encargado la programación del controlador para su sistema de cale… | Método y problemas resueltos |
| Examen jul. 2016 | Problema 1 | La empresa Medi2 quiere desarrollar, en base a un procesador dedicado, un contador digital de p… | Método y problemas resueltos |
| Examen jul. 2017 | Problema 1 | El gráfico muestra, en trazo continuo, la denominada “curva” de una llave termo-magnética. Esta… | Método y problemas resueltos |
| Examen dic. 2017 | Pregunta 1 | Describa el mecanismo de atención a interrupciones en un computador 8086 que dispone de control… | 16.5 y 8086; ej. 16.A |
| Examen feb. 2018 | Problema 1 | El NOBODYLEFT MARKET desea construir un nueva sistema de cajas inteligente, en las que será el… | Método y problemas resueltos |
| Examen jul. 2018 | Problema 1 | La empresa PORKEYE está ingresando en el mercado de “radares” de fiscalización de tránsito y ha… | Método y problemas resueltos |
| Parcial 2018 | Pregunta 3 | En una máquina 8086, en la dirección de memora de 20 bits 0xA12C7 se encuentra la rutina que at… | 16.6 |
| Examen dic. 2018 | Problema 1 | La empresa Neversleep se encuentra desarrollando un sistema de control de una máquina expendedo… | Método y problemas resueltos |
| Examen feb. 2019 | Problema 1 | La empresa IELOU está diseñando su modelo de patineta eléctrica y para su control utilizará un… | Método y problemas resueltos |
| Examen jul. 2019 | Problema 1 | Se desea controlar un sistema de clasificación de paquetes de encomienda que consta de una cint… | Método y problemas resueltos |
| Parcial 2019 | Pregunta 3 | Describa los pasos que realiza una CPU 8086 al recibir un pedido de interrupción. Respuesta 3:… | 16.5 y 8086; ej. 16.A |
| Examen dic. 2019 | Problema 1 | Se propone diseñar un controlador de interrupciones enmascarables para una CPU que cuenta con u… | 16.6, 16.7 y capítulo 11 (diseño secuencial) |
| Examen feb. 2020 | Problema 1 | Se requiere diseñar un controlador de interrupciones para una CPU que cuenta con una entrada de… | 16.6, 16.7 y capítulo 11 (diseño secuencial) |
| Examen feb. 2020 | Problema 2 | La empresa LetItFlow le ha encargado el desarrollo de un sistema de control de las compuertas d… | Método y problemas resueltos |
| Examen jul. 2020 | Problema 2 | Dada la situación de emergencia sanitaria y la reapertura de las grandes superficies comerciale… | Método y problemas resueltos |
| Parcial 2020 | Pregunta 4 | a) Indique al menos dos formas de determinar, a través del hardware, qué controlador de E/S gen… | 16.6 |
| Examen feb. 2021 | Ejercicio 5 | Se desea mantener controladas las algas en una piscina utilizando un procesador dedicado a dich… | Método y problemas resueltos |
| Simulacro de examen feb. 2021 | Ejercicio 5 | Se desea implementar un sistema de control basado en un procesador 8086. El sistema recibe dato… | Método y problemas resueltos |
| Examen mar. 2021 | Problema 3 | Se desea implementar el controlador de un sistema anti-bloqueo de frenos (ABS por su sigla en i… | Método y problemas resueltos |
| Examen jul. 2021 | Problema 3 | Se desea incrementar la seguridad de una sierra ingletadora para uso hogareño, a través de un s… | Método y problemas resueltos |
| Examen dic. 2021 | Problema 1 | Se desea controlar el techo corredizo de un invernadero a través de un sistema de control basad… | Método y problemas resueltos |
| Examen feb. 2022 | Pregunta 4 | Implemente en assembler 8086 un procedimiento que cargue completamente el vector de interrupcio… | 16.5 y 8086 (vector); ej. 16.B |
| Examen jul. 2022 | Problema 2 | La empresa Fit-Flop le ha encomendado la programación de un microcontrolador para su nueva líne… | Método y problemas resueltos |
| 2.º parcial 2022 | Pregunta 4 | Describa el mecanismo de atención a interrupciones en un computador 8086 que dispone de control… | 16.5 y 8086; ej. 16.A |
| Examen feb. 2023 | Problema 2 | La empresa Taquenchi les ha encargado la programación del control principal de su nuevo climati… | Método y problemas resueltos |
| Examen dic. 2023 | Pregunta 2 | Teniendo en cuenta el mecanismo de interrupciones para un procesador 8086 con un controlador de… | 16.5 y 8086; ej. 16.A |
| Examen dic. 2023 | Problema 2 | Se desea construir un sistema que empaque en cajas caramelos de frutilla (rojos) y arándanos (a… | Método y problemas resueltos |
| Examen feb. 2024 | Pregunta 4 | Describa el potencial problema que aparece cuando se conectan varias señales de solicitud de in… | 16.5 y 8086; ej. 16.A |
| Examen jul. 2024 | Ejercicio 1 | Se desea controlar el portón de un garaje que puede subir y bajar. El mismo cuenta con un motor… | Método y problemas resueltos |
| Taller de preparación del 2.º parcial 2024 | Problema 1 | Con la cercanía del verano Cabañas Sécheresse desea instalar un tanque de agua en cada una de l… | Método y problemas resueltos |
| 2.º parcial 2024 | Pregunta 1 | a) Describa dos de los siguientes métodos de identificación del controlador que solicita una in… | 16.6 |
| 2.º parcial 2024 | Ejercicio 2 | Se desea desarrollar un controlador para una bicicleta eléctrica que permita al usuario: i) aju… | Método y problemas resueltos |
| Examen feb. 2025 | Problema 2 | La empresa carteLED nos ha solicitado la programación del controlador dedicado para su nuevo le… | Método y problemas resueltos |
| Examen jul. 2025 | Problema 2 | La empresa El Chinchulín Alegre adquirió una nueva balanza de altas prestaciones para pesar sus… | Método y problemas resueltos |
| 2.º parcial 2025 | Pregunta 3 | a) Explique la diferencia entre acceso a controladores de E/S utilizando espacio de direccionam… | cap. 15 (a) y 16.2 (b) |
| 2.º parcial 2025 | Pregunta 4 | a) Describa la solución que se utiliza en 8086 para determinar qué controlador está realizando… | 16.6 |
| 2.º parcial 2025 | Ejercicio 1 | La empresa UI_Transfer está expandiendo sus servicios y le ha encomendado a usted la programaci… | capítulo X86 (DMA) y Método |
| Examen dic. 2025 | Problema 2 | Se desea construir un prototipo de asistente de manejo de un vehículo (velocidad crucero), el m… | Método y problemas resueltos |
| Examen feb. 2026 | Problema 1 | Se desea construir un receptor de mensajes sincronizados por tiempo. En este sistema, solo se a… | Método y problemas resueltos |
| Examen jul. 2026 | Problema 1 | Se propone la programación de una máquina expendedora (SnackArk), para mejorar las condiciones… | Método y problemas resueltos |
| 2.º parcial 2026 | Pregunta 4 | a) Indique tamaño, ubicación y contenido del vector de interrupciones de 8086. b) Describa la s… | 16.5 y 8086 (vector); ej. 16.B |
| 2.º parcial 2026 | Problema 2 | La empresa Espumita está desarrollando un controlador dedicado para su nueva línea de lavarropa… | Método y problemas resueltos |

: Preguntas y problemas de interrupciones y E/S con interrupciones en el catálogo.


## Resumen del capítulo

::: clave
- **Interrupción:** el hardware de E/S cambia el flujo de ejecución, de forma asincrónica, para ejecutar una rutina de servicio. Se prefiere al polling porque no desperdicia la CPU en bucles de espera.
- **La CPU, al aceptar:** termina la instrucción, salva IP (y en Intel también FLAGS y CS), identifica al controlador, toma la dirección del vector, enmascara las interrupciones y salta.
- **Nivel o flanco:** por flanco se pierden pedidos en OR cableado si la rutina sale sin que INT haya vuelto a 0.
- **Identificación:** por líneas independientes, INT/INTA en cadena (prioridad por posición), el 8259 o por software (recorrido lineal, por tabla o round-robin).
- **Enmascarar** (IF, `CLI`/`STI`, global) no es lo mismo que **deshabilitar** (bit del controlador, selectivo). NMI no se puede enmascarar.
- **No dedicada:** salvar registros, `disable()` antes de instalar, lógica en las rutinas, `main` termina. **Dedicada:** `while (1)`, se puede no salvar.
- **8086:** el vector está en 0–1023 y la entrada n en `4·n` (primero el desplazamiento, después el segmento); `INT` hace `PUSHF`, `PUSH CS`, `PUSH IP` con IF = TF = 0; `IRET` desapila al revés; `IN`/`OUT` con el puerto en DX; las variables se acceden con `CS:`.
- **Método:** inventario de puertos → dedicada o no → máquina de estados → ticks = plazo × frecuencia → variables → `main` → rutinas → repaso contra la letra.
:::

## Fuentes del capítulo

- **N15.** Notas de Teórico 15, *Entrada/Salida*, versión 4.4 (2026), §§15.2 y 15.5.2. `Material_Curso/Temario/12_Entrada_Salida_e_Interrupciones/Notas_15_Entrada_y_Salida_2026_v4.4.pdf`. *Uso:* buses, E/S aislada y mapeada, registros.
- **N16.** Notas de Teórico 16, *Interrupciones* (archivo `Notas_16_Interrupciones_2026_v4.6.pdf`; la portada dice versión 4.4 – 2026), §§16.2–16.9. *Uso:* toda la teoría de interrupciones.
- **N8086-3.** Notas 8086, parte 3: Interrupciones y DMA (2017). `Temario/11_Arquitectura_Intel_x86/Notas_8086_Parte3_Interrupciones_y_DMA_2017.pdf`. *Uso:* vector, 8259, IF, comparación aislada/mapeada.
- **CART.** Cartilla Intel del curso, filas INT, IRET, PUSHF y POPF. `Temario/11_Arquitectura_Intel_x86/cartillaIntel.pdf`. *Uso:* semántica de las instrucciones.
- **P9, P10.** Práctico 9 (2026) `Letra-Interrupciones.pdf`; Práctico 10 (2026) `Practico10.pdf`. *Uso:* notación `in`/`out`/`enable`/`disable`, preguntas.
- **PP10.** Presentación del Práctico 10 (2026), `Presentacion-practico10.pdf`. *Uso:* patrón de instalación.
- **T9, T10.** Talleres 9 y 10 (2026), `taller09.pdf`, `taller10.pdf`. *Uso:* preguntas teóricas y práctica.
- **OF-P9.** OpenFING, Práctico 2020, Práctico 9, ejercicios 1 y 7, `Material_Curso/OpenFING/Practico_2020/2020_practico_09_ej01_ej07.md`, bloques 00:45:26–00:50:25 y 00:55:29–01:00:29. *Uso:* dedicada o no dedicada, `disable()`, dónde va la lógica.
- **OF-P10.** OpenFING, Práctico 2020, Práctico 10, ejercicio 3, `2020_practico_10_ej03.md`, bloques 00:35:18–00:40:17 y 00:45:19–00:52:23. *Uso:* `CS:` en las rutinas, vector, deshabilitar al instalar.
- **E2602, E2607, E2507, E2512, E2502.** Exámenes del 11/02/2026, 23/07/2026, 23/07/2025, 15/12/2025 y 13/02/2025, letras y soluciones oficiales, `Material_Curso/Pruebas_anteriores/Letras y soluciones - Exámenes Anteriores-20261125/`. *Uso:* ejercicios resueltos y conteo.

Las transcripciones de OpenFING son automáticas: se usan como aporte docente parafraseado, no como cita textual.

**Verificación:** `Proyecto/Verificaciones/V6_01_ES_Interrupciones/verif_01.c` (gcc, tres simulaciones de eventos). **Pendiente:** ejecutar el 8086 del ejercicio 1 en un simulador; el ArquiSim del curso (`Temario/11_Arquitectura_Intel_x86/Simulador Arquisim/`) usa otro dialecto de ensamblador.

- **Nota completa:** *Notas de Teórico: Interrupciones* (`Material_Curso/Temario/12_Entrada_Salida_e_Interrupciones/Notas_16_Interrupciones_2026_v4.6.pdf`), con figuras recortadas del PDF.
- **Clases (OpenFING):** Teórico 2022, clases 17 y 18 (`Material_Curso/OpenFING/Teorico_2022/2022_clase_17_interrupciones_1.md`, `2022_clase_18_interrupciones_2.md`); Teórico 2014, clase 18 (`Teorico_2014/2014_clase_18_interrupciones_2.md`); Práctico 2020, Prácticos 9 y 10. Marcas de tiempo en cada recuadro.
- **Libros:** Stallings, 8.ª ed., sec. 7.3–7.4, p. 225–233; Mano, 3.ª ed., sec. 11-5, p. 409–410; CS:APP, 3.ª ed., sec. 8.1.2, p. 762 (páginas impresas).
- **Preguntas resueltas:** `solParcial2019.pdf` (P3), `solParcial2018.pdf` (P3), `solExAC202402.pdf` (P4), con sus soluciones oficiales.

