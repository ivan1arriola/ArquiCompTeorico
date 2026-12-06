# Capítulo 15 · Entrada y salida {#cap-15}

## En el examen

Este capítulo da la base de hardware de la E/S: buses, controladores, registros y las dos formas de acceder a ellos. En el examen aparece de dos maneras:

- **Preguntas de teoría** sobre la comunicación de la CPU con los controladores y la diferencia entre E/S aislada y mapeada en memoria.
- **Como base de todos los problemas de E/S con interrupciones** (capítulo 16): leer y escribir puertos con `in` y `out`, y manejar bits de estado y de control con máscaras.

| Origen | Qué se pide | Dónde está en el libro |
|---|---|---|
| Examen julio 2019, Pregunta 3 | Comunicación CPU–controladores; dos arquitecturas de E/S | 15.5.2 y ejercicio 15.A |
| Segundo parcial 2025, Pregunta 3 | a) E/S aislada vs. mapeada; b) polling vs. interrupciones | a) 15.5.2; b) capítulo 16. Ejercicio 15.B |
| Primer parcial 2022, Pregunta 3 | Uso de los buses de dirección y datos; valores en la etapa FETCH | 15.2 y capítulo 14 |
| Parcial 2023, Pregunta 3 | Valores en los buses de direcciones y datos al ejecutar un `MOV` | 15.2 y capítulo X86 |
| Todos los problemas de E/S (ver capítulo 16) | Puertos de solo lectura o solo escritura, bits de estado y control | 15.5.2 y Método |

: Apariciones del tema en el catálogo de parciales y exámenes (`Material_Curso/Pruebas_anteriores/`).

**Objetivos de aprendizaje 2026** (E/S [Uso] e Interrupciones [Evaluación]): *identificar y describir los diferentes componentes de hardware que intervienen en la interacción con un dispositivo de entrada/salida* [Recordar] y *escribir programas en lenguaje C que interactúen con dispositivos de E/S a través de las sentencias IN y OUT* [Crear]. Los objetivos de polling, identificación de interrupciones y rutinas de atención se tratan en el capítulo 16.

## La Nota 15 completa

Lo que sigue es el texto íntegro de las *Notas de Teórico: Entrada/Salida* (versión 4.4, 2026), con sus figuras. Los recuadros intercalados son aportes que no están en la Nota.

<!-- Nota 15, p. 2 -->

### 15.1 Introducción

En este capítulo vamos a completar la presentación de la arquitectura von Neumann, introduciendo la parte de entrada y salida, encargada de vincular a la computadora (hasta ahora conjunto CPU+Memoria) con el mundo exterior.

La entrada/salida (habitualmente anotada E/S) actúa como interfaz entre los programas que ejecuta la CPU en base a las instrucciones y los datos almacenados en la memoria, con los dispositivos que permitirán interactuar con el mundo físico, permitiendo así por un lado introducir la información a procesar en el sistema (entrada) y por otro presentar el resultado de ese proceso de modo inteligible para el ser humano (o al menos de manera más amigable que la de medir diferencias de potencial en los circuitos).

Los dispositivos que permiten la interacción de los usuarios con el sistema se denominan periféricos. Esta denominación obedece a razones históricas, que se remontan a la época en que un computador ocupaba una sala entera, donde la capacidad de proceso se ubicaba en el centro (de allí Unidad Central de Proceso) y los dispositivos de interacción con el usuario estaban a su alrededor (en la periferia).

### 15.2 Buses

La conexión de la CPU, la Memoria y la Entrada/Salida, se realiza mediante grupos de "líneas" que comunican tres tipos de información: dirección, datos y control. Esta agrupación se denomina bus (su nombre hace alusión al hecho que recorre todos los sub-sistemas a conectar).

![](figuras/n15/bus.png){width=40%}

Por lo indicado en este bus principal pueden distinguirse a su vez tres buses secundarios:

- **bus de direcciones:** formado por las líneas de conexión que transportan las direcciones de memoria o E/S a ser accedidas durante la transferencia
- **bus de datos:** formado por las líneas de conexión que transportan la información que es transferida sobre el bus entre los distintos componentes conectados
- **bus de control:** formado por las líneas de conexión que transportan señales que controlan el uso del bus y la comunicación sobre el mismo. Algunas de las señales típicas presentes en este bus son:
    - Memory_Read (indica una operación de lectura sobre la memoria)
    - Memory_Write (indica una operación de escritura sobre la memoria)
<!-- Nota 15, p. 3 -->
    - I/O_Read (indica una operación de lectura sobre la entrada/salida)
    - I/O_Write (indica una operación de escritura sobre la entrada/salida)
    - Bus_Request (indica que un sub-sistema desea tomar control del bus para iniciar una transferencia)
    - Bus_Grant (confirma que el bus está disponible para quien lo solicitó)
    - Transfer_ACK (confirma la recepción de una transferencia de información)
    - Interrupt_Request (indica un pedido de interrupción desde un sub-sistema hacia la CPU)
    - Interrupt_ACK (confirma la aceptación del pedido de interrupción)
    - Clock (sincroniza las actividades del bus y sus señales)
    - Reset (fuerza el reset de todos los componentes conectados al bus)

El bus de direcciones transporta información que permite identificar y seleccionar las posiciones de memoria a leer ó escribir y/o las entidades de E/S con las que se va a interactuar. El bus de datos transporta los datos leídos o a escribir ya sea en la memoria o en los dispositivos de E/S (traspaso de información entre los sub-sistemas). El bus de control permite la administración de la comunicación entre la CPU, la Memoria y la E/S.

::: docente
**Para qué sirve cada sub-bus** (Teórico 2022, clase 16, 00:05:03–00:15:12). El bus de direcciones dice *qué* se quiere acceder: es "un conjunto de cablecitos" donde se coloca el número binario de la dirección del objeto en el otro subsistema. Por el bus de datos viaja la información seleccionada; el sentido depende de la operación y de quién mira (una escritura de la CPU es una recepción para la memoria). El bus de control lleva las señales que hacen posible el diálogo: lectura o escritura, relojes de sincronismo, pedido y concesión del bus y el pedido de interrupción, que se estudia en el capítulo 16.
:::

::: libro
**Mano (3.ª ed.), sec. 11-2, p. 388–389, Fig. 11-1.** El bus de E/S tiene líneas de datos, de dirección y de control. Cada interfaz conectada al bus tiene un decodificador de direcciones: cuando reconoce su propia dirección habilita el camino entre el bus y su dispositivo, y las demás quedan deshabilitadas. Junto con la dirección, la CPU pone en las líneas de control un *código de función* o *comando de E/S*, de cuatro tipos: **control** (activar el periférico y decirle qué hacer), **estado** (consultar condiciones y errores, que se marcan con bits de un registro de estado), **salida de datos** y **entrada de datos**. Son los mismos cuatro tipos de registro que la Nota describe en 15.5.2.
:::


En general un bus está definido por un conjunto de características que incluyen:

- especificaciones mecánicas (conectores)
- especificaciones eléctricas (niveles de voltajes y/o corriente), bits de dirección y de datos y consideraciones de "timing" (tiempo) de las señales involucradas incluyendo el reloj de sincronismo
- protocolo de comunicaciones

En particular cuando hablamos del "protocolo de comunicaciones" nos estamos refiriendo al conjunto de reglas que debe seguir cualquier entidad conectada al bus para hacer uso del mismo a los efectos de realizar un intercambio de información con otra entidad.

Según sea el tamaño del sub-bus de datos se habla de buses de 16, 32 o 64 bits (estos son los tamaños habituales al presente). También caracteriza a un bus si el sub-bus de datos es separado del sub-bus de direcciones o está multiplexado en el tiempo con él. En particular estas dos características, unidas a la frecuencia del reloj utilizado para el sincronismo, determinan la capacidad de transferencia de información del bus.

Según sean las características del protocolo de comunicaciones se distinguen distintos tipos de buses. Una primera clasificación posible es en base a su complejidad:

- **Bus Simple.** Este tipo de buses se implementan en una filosofía "Master-Slave" ("Maestro-Esclavo"). Existe una sola entidad que controla el uso del bus en todo momento (el "Master"), típicamente la CPU, quien inicia, controla y participa de todas las transferencias que se realizan en el bus. Todas las transacciones sobre el bus se realizan bajo su supervisión. Las entidades "esclavas" que deseen utilizar el bus tienen que esperar ser habilitadas por el "maestro", el cual o bien utiliza técnicas de "polling" (consulta) para determinar si una entidad esclava desea hacer una transferencia o bien dispone de algún mecanismo por el cual la entidad interesada en realizar una transferencia le avisa de este interés (ej: por un pedido de interrupción).

<!-- Nota 15, p. 4 -->

- **Bus Inteligente.** En estos buses cualquier entidad conectada puede tener, al menos potencialmente, la capacidad de convertirse en el "Master" del bus (se dice que tiene la capacidad de "bus mastering") y comandar una transferencia. Al momento que una o varias entidades requieren hacer uso del bus ocurre una competencia por el uso del mismo, la cual es resuelta por un mecanismo de arbitraje que determina cuál de los contendientes pasa a ser el "master", mientras que el resto permanecerá como "slave" hasta que se termine la transacción.

En función de cómo sea este mecanismo de arbitraje se distinguen, a su vez, las siguientes categorías de bus:

- **Bus con Arbitraje Centralizado.** Un bus con este tipo de arbitraje se denomina Jerárquico. En estos buses hay una entidad que tiene mayor jerarquía que las demás (típicamente la CPU) y es la responsable de entregar el control del bus a las entidades que lo requieran. La entidad interesada en utilizar el bus le avisa de este interés ("bus request") y el árbitro la habilita a utilizarlo ("bus grant").
- **Bus con Arbitraje Distribuido.** Un bus con este tipo de arbitraje es denominado Equitativo. En estos buses todas las entidades conectadas tienen el mismo "rango" y no existe un árbitro central, sino que el mecanismo de asignación del bus tiene su inteligencia distribuida entre todas las entidades con capacidad de "bus mastering". Cuando dos o más entidades requieren simultáneamente del bus se aplica un mecanismo de arbitraje que determina cuál de los contendientes por el uso del bus tendrá el control del mismo en ese momento y cuál(es) tendrá(n) que esperar hasta que quede liberado nuevamente. Este arbitraje, a diferencia del caso anterior, se resuelve por una especie de votación entre los distintos contendientes, sin la necesidad de contar con un árbitro fijo y central.

::: docente
**Un arbitraje distribuido sencillo** (Teórico 2022, clase 16, 00:35:25–00:40:29). Se numeran los conectores (*slots*) del bus y, cuando hay contienda, gana el de número más bajo. Es fácil de implementar pero es **jerárquico**: si el slot 1 usa mucho el bus, los demás esperan. Para hacerlo más equitativo, los que perdieron la primera contienda son los únicos que compiten en las siguientes, hasta que todos usaron el bus; recién ahí pueden entrar nuevos competidores. En cada contienda hay jerarquía, pero "visto en el macro tiempo" desaparece.
:::


Existe otra clasificación de los buses que apunta a categorizarlos según sea la aplicación a la que se destinan, en función de la ubicación de las entidades a conectar en relación a lo que se podría definir como "frontera" del sistema. Si bien esta clasificación es discutible y eventualmente varía con el tiempo ó con el alcance de lo que consideremos "sistema", los buses se suelen distinguir entre:

- **Internos** cuando se utilizan para conectar sub-sistemas dentro de la "frontera" del sistema. El caso más típico e indiscutible de un bus interno es el "bus de memoria" (que conecta la CPU con los bancos de memoria)
- **Externos** cuando se utilizan para conectar sub-sistemas fuera de dicha frontera. Los casos más típicos y claros de este tipo de buses lo constituyen el bus SCSI (Small Computer System Interface) que se puede utilizar para conectar básicamente dispositivos de almacenamiento masivo (discos rígidos y unidades de cinta), y el bus USB (Universal Serial Bus) que se puede utilizar para conectar una variedad muy amplia de dispositivos (discos, impresoras, "mouses", escáners, etc).

### 15.3 Buses de Expansión

Por otra parte están los que podemos denominar buses de expansión, que se

<!-- Nota 15, p. 5 -->

utilizan para conectar placas de circuito adicionales (tarjetas de expansión ó expansion boards ó expansion cards) a la placa de circuito principal del sistema (placa madre o motherboard). En la casi totalidad de las computadoras actuales estos buses de expansión están contenidos dentro del chasis del equipo por lo que podríamos considerarlos internos, aunque si el "sistema" que consideráramos fuera la placa principal, entonces habría que clasificarlos como externos.

Los buses de expansión se identifican claramente en un sistema porque poseen un conector "hembra" característico, normalmente diseñado para insertar en él una placa de circuito con sus contactos en la propia placa, sin necesidad de un conector "macho" (aunque hay buses que utilizan conectores tanto en la placa madre como en la de expansión).

Es destacable el hecho que, si bien como concepto arquitectónico el bus de expansión estuvo presente en la mayoría de los diseños de computadoras desde los inicios de la industria, es a partir de la mitad de la década de los '70 que toma un interés especial. A partir de la microcomputadora Altair 8800, pero en especial a partir de la Apple II, el bus de expansión se convierte en un actor clave en la industria de la computación, ya que al poner en "dominio público" la especificación del mismo, se abre la posibilidad que fabricantes distintos del diseñador original del computador puedan producir "tarjetas de expansión" compatibles con dicho sistema, formándose una industria completa que gira alrededor de las ampliaciones y opciones para los sistemas básicos. Entre otras cosas el éxito de la estrategia de Apple y su "diseño de bus abierto" forzó a IBM a incursionar en la misma senda al lanzar su PC en 1981, lo que terminó de cambiar las reglas de una industria que, hasta ese momento, basaba la diferenciación de su oferta y la competitividad en diseños propietarios y cerrados a otros actores.

::: docente
**Por qué importan los buses de expansión** (Teórico 2022, clase 16, 00:40:29–00:50:33). Sin bus de expansión, cambiar un monitor monocromático por uno color obligaba a rediseñar la placa. El bus de expansión es una especificación **mecánica** (el conector), **eléctrica** (bits de dirección y datos, niveles, reloj) y de **protocolo**, que permite agregar una tarjeta sin rediseñar la computadora. La idea de Wozniak fue publicar la especificación del bus de la Apple II; IBM la copió en el PC y de ahí surgió el bus ISA.
:::


A continuación veremos algunos ejemplos de buses de expansión.

##### Buses de Expansión en los PCs

- **ISA (Industry Standard Architecture).** Este bus corresponde al incorporado por IBM en su modelo PC-AT en 1984. Es un bus de 16 bits de datos y 24 bits de direcciones no multiplexados, del tipo "maestro-esclavo". Básicamente es una extensión del bus del microprocesador 80286 utilizado en esos sistemas, con poca inteligencia y un reloj de sincronismo de 8 MHz, con una tasa de transferencia máxima de 16 MBps.

La siguiente fotografía muestra los conectores de la placa madre de un computador con bus ISA.

![Tomado de Wikipedia - Foto tomada por Jorge González](figuras/n15/img-005-000.jpg){width=62%}

<!-- Nota 15, p. 6 -->

- **MCA (Micro Channel Architecture).** Este bus fue incorporado por IBM en su frustrada línea de computadoras PS/2 en 1987, en un intento de retomar el control de la industria de tarjetas de expansión y, en especial, de frenar el fenómeno de los sistemas "clone" (clonado). Es un bus inteligente con capacidad de "bus mastering" y arbitraje centralizado, de 32 bits de datos y 32 bits de direcciones, no multiplexados, independiente del tipo de procesador de la placa madre y un reloj inicial de 10 MHz (tasa de transferencia de 20 MBps a 40 MBps).
- **EISA (Extended Industry Standard Architecture).** Este bus fue diseñado por los distintos fabricantes de PCs "compatibles" en reacción al Microcanal de IBM. Es una extensión del bus ISA a 32 bits (32 bits de datos y 32 bits de direcciones no multiplexados), con dos modalidades de funcionamiento: una con capacidad de "bus mastering" (arbitraje centralizado) y otra del tipo master-slave para funcionar como un ISA. El diseño de su conector, así como la posibilidad de trabajar en las dos modalidades, le permitió soportar tarjetas ISA al mismo tiempo que las "nuevas" tarjetas EISA (aunque sacrificando prestaciones). Si bien esto no fue suficiente para sobrevivir al paso del tiempo, logró su objetivo inmediato: destruyó totalmente la estrategia de IBM y la obligó a abandonar la MCA. El reloj del bus era de 8 MHz (como el ISA), con una tasa de transferencia máxima de 32 MBps.
- **VLB (VESA Local Bus - VESA = Video Electronics Standards Association).** Este bus fue una propuesta impulsada por los fabricantes de tarjetas de video que necesitaban de un mayor ancho de banda de transferencia que el ofrecido por el bus EISA, principalmente para la conexión de la tarjeta de video gráfica. Consistió básicamente en volver a la idea de "amplificar" el bus interno del microprocesador, en este caso del 80486. Es de 32 bits y trabaja a 33 MHz (igual que dicho micro).
- **PCI (Peripheral Component Interconnect).** Este bus fue desarrollado inicialmente por Intel y apareció en 1992 (versión 1.0), aunque la primera versión de amplia difusión fue la 2.0, de 1993, que definió los conectores y las tarjetas. Actualmente sus especificaciones son mantenidas por PCI-SIG (PCI Special Interest Group) un consorcio de empresas entre las que, naturalmente, está Intel. Es un bus que acepta configuraciones de 32 bits de datos y 32 bits de direcciones ó, con un conector más grande de 64 bits, multiplexados. Su primera versión fue con un reloj de 33.33 MHz, para una tasa de transferencia de 133 MBps (266 MBps cuando se implementaba en 64 bits). Al igual que el MCA y el EISA es un bus con capacidad de "bus mastering" y arbitraje centralizado. La versión 2.1 de la especificación pasó a soportar un reloj de 66.67 MHz, con una tasa de transferencia de 266 MBps y comenzó a soportar tarjetas con voltajes de 3.3 Volts, además de los tradicionales 5 Volts. La especificación 3.0 pasó a usar solamente 3.3 Volts. Su evolución, el PCI-X (propuesto por Compaq, IBM y HP en 1998), utiliza un reloj de 133 MHz, lleva la tasa de transferencia a 1066 MBps y el PCI-X 2.0 utiliza un reloj de 266 MHz para una tasa de transferencia de 2133 MBps. A fines de la década de los '90 y comienzos de este siglo, el bus PCI terminó por desplazar completamente a los buses MCA y EISA, convirtiéndose en el único estándar en materia de buses de expansión de la arquitectura PC, con la excepción del bus AGP.

<!-- Nota 15, p. 7 -->

La siguiente fotografía muestra los conectores de la placa madre de un computador con bus PCI.

![Tomado de Wikipedia - Foto tomada por Jorge González](figuras/n15/img-007-001.jpg){width=55%}

- **AGP (Accelerated Graphics Port - Advanced Graphics Port).** Este bus fue diseñado por Intel teniendo en mente la conexión de tarjetas gráficas de video (como su nombre lo indica). Desde 1997 se sucedieron distintas especificaciones, todas de 32 bits y con un reloj base de 66 MHz: el AGP 1.0 definió los modos 1x (266 MBps) y 2x, que utiliza la técnica de “double pump” (usa ambos flancos del reloj para transferir datos) llevando la tasa de transferencia a 533 MBps; el AGP 2.0 agregó el modo 4x (4 transferencias por ciclo de reloj, 1066 MBps) y finalmente el AGP 3.0 introdujo el modo 8x (8 transferencias por ciclo de reloj), que alcanza 2133 MBps.
- **PCI Express (PCIe).** Este bus fue desarrollado por el consorcio PCI-SIG como evolución del PCI. Tiene un diseño radicalmente distinto: es un bus de múltiples conexiones serie en lugar de ser un bus paralelo como el PCI y sus antecesores. Esta condición le permite dos características interesantes al momento de evaluar rendimientos: puede transmitir en forma “full-duplex” en cada conexión (“lane” en la terminología PCIe) es decir los dos nodos que se comunican pueden transmitir simultáneamente, y puede utilizar velocidades de reloj muy altas. Tener presente que los buses paralelo tienen una limitante en la velocidad de reloj porque padecen el fenómeno del “skew” que consiste en que las señales transmitidas por conductores paralelos pueden llegar desfasadas en el tiempo si los conductores tienen distinto largo, llevando a confundir bits de una palabra con bits de la siguiente. A medida que la frecuencia sube las diferencias de largo de los conductores se hacen cada vez más críticas e imposibles de resolver en la práctica. Usando técnicas de paralelismo asíncrono el PCIe puede transmitir por varias conexiones en forma simultánea, multiplicando la capacidad de transferencia de información por la cantidad de conexiones (“lanes”) disponibles. Es así que surgen las variantes x1, x2, x4, x8, x16 y x32 del bus, en función de la cantidad de conexiones serie en paralelo que posee el bus. Las implementaciones actuales no incluyen la x32 (aunque sí está en la especificación). Como referencia, cada “lane” de PCIe 1.0 transfiere 250 MBps en cada sentido, valor que se duplica en PCIe 2.0 (500 MBps) y casi vuelve a duplicarse en PCIe 3.0 (aprox. 985 MBps);

<!-- Nota 15, p. 8 -->

así, por ejemplo, un slot x16 PCIe 2.0 alcanza 8 GBps por sentido. Una tarjeta PCIe puede insertarse en un slot de mayor paralelismo (ej: una x1 se puede colocar en una ranura x4). Lo inverso también es cierto, ya que el protocolo negocia el funcionamiento en función de las conexiones eléctricas disponibles, pero para esto el conector del slot debe tener un diseño especial (abierto en un extremo). La siguiente foto muestra distintos tipos de slots PCIe (de arriba hacia abajo: x4, x16, x1, x16 y un PCI estándar de 32 bits):

![Tomado de Wikipedia - Foto tomada por Snickerdo](figuras/n15/img-008-002.jpg){width=45%}

##### Otros Buses de Expansión

Obviamente los buses de expansión que se han utilizado y se utilizan en los computadores personales no son los únicos existentes. De hecho no fueron los PCs los primeros sistemas en contar con esta forma de conectar tarjetas de circuito adicionales y hay buses que perduran hasta hoy en día, aunque opacados por la difusión de los vinculados al mundo del PC.

Veamos un par de ejemplos relevantes:

- **VMEbus (VERSA Module Eurocard Bus).** Es un bus histórico que tiene sus orígenes en la década del 70. Fue diseñado por Motorola, originalmente para su familia de microprocesadores 68000. Mantiene su aplicabilidad en sistemas embebidos y sistemas de control en general. Es un bus inteligente con arbitraje centralizado, realizado por la tarjeta que se inserte en la primera ranura, con prioridad jerárquica o circular. Utiliza conectores (formato DIN europeo) tanto en la tarjeta de expansión como en el “backplane” (conjunto de conectores “macho” con alimentación que implementa el bus). Un sistema construido con VMEbus dispone de un chasis con el “backplane” y la fuente de alimentación en el cual se insertan las tarjetas. El procesador (tarjeta que contiene el microprocesador y la memoria) es una tarjeta que se inserta como cualquier otra de expansión (normalmente en el primer slot para oficiar como árbitro del bus).

La siguiente fotografía muestra un chasis con bus VME y una tarjeta para el mismo.

<!-- Nota 15, p. 9 -->

![Tomado de la página web de ITCN](figuras/n15/img-009-005.jpg){width=55%}

- **NuBus.** Este bus fue originalmente desarrollado por el MIT (Massachusetts Institute of Technology) como parte de un proyecto de un sistema denominado NuMachine que nunca fue completado. El diseño fue tomado primeramente por Texas Instruments para su sistema TI Explorer (una máquina diseñada para trabajar en lenguaje LISP) y su sistema S1500 (un multiprocesador basado en UNIX). Luego Apple adoptó una versión modificada (con un solo conector) para su familia de computadores Macintosh (luego Apple adoptó el bus PCI y abandonó el NuBus). Es un bus inteligente, de 32 bits, con capacidad de bus mastering, con arbitraje distribuido. Utiliza conectores tanto en la tarjeta como en la placa principal. Texas Instruments lo implementó en formato Eurocard (similar al VMEbus) con backplane pasivo, mientras que Apple lo implementó con un único conector por tarjeta (en vez de tres) y sobre la placa principal de las Macs.

La siguiente fotografía muestra una tarjeta de expansión para una computadora Apple Macintosh basada en este bus:

![Tomado de Wikipedia - Foto tomada por Danamania](figuras/n15/img-009-003.jpg){width=45%}

<!-- Nota 15, p. 10 -->

El siguiente esquema muestra la especificación mecánica del NuBus original de TI:

![Tomado del manual de Texas Instruments 2242825-0001 NuBus Specifications](figuras/n15/img-010-006.png){width=60%}

### 15.4 Periféricos de Entrada/Salida

Los dispositivos periféricos de entrada/salida son los que realizan el vínculo del computador con el mundo exterior. A través de ellos se realiza el ingreso de programas y datos a procesar (mediante teclados, lectores de distinto tipo, etc) y se obtienen los resultados del proceso de la información en un formato que sea "legible" para el ser humano (impreso en papel, desplegado en una pantalla, etc) ó se provoca alguna alteración del mundo físico circundante (ej: encendido de una luz). A este tipo de periféricos a veces se los denomina "de interfaz" o "transductores".

Si bien no son estrictamente dispositivos de "entrada/salida" también se incluyen entre ellos a los dispositivos de almacenamiento masivo de información (discos, cintas). También están los dispositivos de comunicación, que permiten intercambiar información con otros sistemas.

Algunos ejemplos de estos dispositivos son:

**Transductores:**

- Teclado
- Apuntador (más conocido como Ratón)
- Impresora (Matriz, Chorro de Tinta, Láser)
- Monitor (CRT, LCD, Plasma)
<!-- Nota 15, p. 11 -->
- Escáner
- Tableta de Digitalización

**Almacenamiento:**

- Diskettera
- Disco Magnético
- Disco Óptico (CD, DVD)
- Cinta (QIC, DAT, DLT)

**Comunicación:**

- Módem (Analógico, RDSI, ADSL)
- Red Ethernet

### 15.5 Controladores de E/S

La arquitectura de E/S maneja el concepto de “controlador de E/S”. Un controlador de E/S es la parte del periférico que contiene su inteligencia y por tanto lo “controla”. La denominación es heredada del pasado cuando una impresora o una unidad de cinta tenían por un lado un “armario” que contenía el mecanismo (martillos de impresión, motores de arrastre, cabezas magnéticas, etc) y por otro lado otro armario que contenía los circuitos que manejaban esos mecanismos, accionando los martillos, los motores, decodificando señales, etc. Este último “armario” era el “controlador”.

En la actualidad la parte mecánica del dispositivo y la inteligencia que lo controla están en el mismo gabinete, o al menos la inteligencia está distribuida entre el gabinete del periférico y el gabinete de la computadora. Dos ejemplos de casos extremos pueden ser por un lado un monitor gráfico (la caja del periférico tiene casi ninguna inteligencia vinculada a la generación de las imágenes que muestra y toda la inteligencia se concentra en el “controlador de video gráfico” que reside en el computador) y por el otro lado una impresora láser (que incluye una verdadera computadora interna para generar las imágenes que debe imprimir y manejar todo el complejo mecanismo de impresión y en el computador solo reside una “interfaz” para comunicar los datos a imprimir).

#### 15.5.1 Conexión de los Controladores de E/S

Existen distintas variedades en la forma que un controlador se conecta con un computador, en particular teniendo en cuenta su lugar de residencia: si en el gabinete del periférico, si en el gabinete del computador o distribuido entre ambos.

Veremos a continuación la representación esquemática de algunos de estos casos:

**1) El controlador de E/S está contenido en el gabinete del computador**

*a) El controlador de E/S está conectado directamente al bus interno del sistema*

Este es el caso del controlador de video de un computador personal basado en bus ISA (Nota: en estos ejemplos estamos teniendo en cuenta que el bus ISA es prácticamente el bus interno con sus señales amplificadas).

<!-- Nota 15, p. 12 -->

![](figuras/n15/conex-1a.png){width=52%}

*b) El controlador de E/S está conectado a un bus distinto al bus interno del sistema, el cual se conecta al bus interno a través de un adaptador*

![](figuras/n15/conex-1b.png){width=52%}

Es el caso de un controlador de video en un computador personal con bus PCI ó AGP. Es de notar que es habitual en la terminología asociada a la tecnología PCI denominar “bridge” (puente) a este adaptador.

**2) El controlador de E/S está contenido en el gabinete del periférico**

En este caso no se da la situación que el controlador de E/S pueda estar conectado directamente al bus interno del sistema porque dicho bus no está diseñado para soportar largos recorridos de la señal. Por eso se requiere una interfaz ó un bus del tipo externo que habilite la conexión. La diferencia entre interfaz y bus es que la interfaz permite la conexión de un único dispositivo, por lo que su protocolo de comunicaciones es más sencillo y no necesita de un algoritmo de administración del uso compartido.

Podemos distinguir las situaciones:

*a) Se utiliza una interfaz conectada directamente al bus interno del sistema*

<!-- Nota 15, p. 13 -->

Es el caso de una impresora conectada por un puerto paralelo a un computador personal con bus ISA.

![](figuras/n15/conex-1c.png){width=62%}

*b) Se utiliza un adaptador de bus conectado directamente al bus interno del sistema*

Es el caso de un disco SCSI (Small Computer System Interface) en un computador con bus ISA.

Estamos considerando que el hecho que el disco de un computador personal está contenido en el gabinete esto no modifica el hecho que también puede estar fuera, cuando se utiliza el estándar SCSI. En este caso la ubicación tiene que ver con aspectos mas vinculados a la comodidad y a la economía que a requerimientos técnicos.

![](figuras/n15/conex-2a.png){width=62%}

<!-- Nota 15, p. 14 -->

*c) Se utiliza un adaptador de bus conectado a un bus distinto del bus interno*

Es el caso de un disco SCSI (Small Computer System Interface) en un computador con bus PCI.

![](figuras/n15/conex-2b.png){width=62%}

**3) El controlador de E/S está distribuido entre el gabinete del computador y el del periférico**

Es el caso del teclado de un computador personal, donde parte de la inteligencia reside en el propio teclado (posee un microcontrolador que realiza el barrido de las teclas para determinar si hay alguna presionada) y parte en la placa principal del computador (donde otro microcontrolador realiza algunas funciones de conversión de códigos y repetición de teclas).



![](figuras/n15/conex-3.png){width=62%}

::: docente
**Adaptador y *bridge*** (Teórico 2022, clase 16, 01:31:14–01:36:14). Un adaptador conecta el bus de expansión con un bus externo, como SCSI o SATA; si además tiene inteligencia propia (por ejemplo, arma un RAID espejando dos discos), "pasa a ser casi un controlador". *Bridge* es el nombre que recibe lo que convierte el bus interno CPU–memoria en el bus de expansión (PCI, PCI Express). El bus ISA no necesitaba *bridge* porque era el bus interno de la CPU amplificado eléctricamente; EISA, Micro Canal, PCI y PCI Express sí, porque son buses inteligentes y arbitrados.
:::


<!-- Nota 15, p. 15 -->

#### 15.5.2 Acceso a los Controladores de E/S

La comunicación de la CPU con los controladores de E/S se realiza a través de posiciones de memoria especiales de estos dispositivos, las que son accesibles también para la CPU. Existen dos tipos de arquitecturas de E/S respecto a la forma de acceso desde la CPU:

1) La CPU dispone de un espacio de direcciones reservado para la E/S, el cual es accedido por instrucciones especialmente destinadas para ese fin (típicamente identificadas como in y out). Un ejemplo de este enfoque es la familia de procesadores Intel.

2) La CPU accede a los controladores de E/S como si se trataran de posiciones normales de memoria, utilizando para tales fines cualquier instrucción que acceda a memoria. Un ejemplo de este diseño es la familia de procesadores SPARC de Sun Microsystems (y en general la mayoría de los diseños RISC).

::: docente
**La convención del curso** (Teórico 2022, clase 16, 01:36:14–01:41:18). Las dos filosofías son *espacio compartido con la memoria* (leer o escribir un controlador es lo mismo que leer o escribir la memoria) o *espacio propio*, con instrucciones específicas IN y OUT. El 8086 tiene espacio propio. En el curso, en los programas de E/S en alto nivel **se asume siempre espacio propio**: `in(dirección)` es una función que devuelve el valor leído y `out(dirección, valor)` es un procedimiento que lo escribe. En assembler se usan las instrucciones IN y OUT de la cartilla.
:::

::: libro
**Stallings (8.ª ed.), sec. 7.3, p. 227–228, Fig. 7.5.** Con E/S **mapeada en memoria** hay un único espacio de direcciones: con 10 líneas de dirección se soportan en total 2^10^ = 1024 posiciones entre memoria y E/S, en cualquier combinación, y alcanza con una línea de lectura y una de escritura. Con E/S **aislada** el bus tiene además líneas de comando de entrada y salida: con 10 líneas se soportan 1024 posiciones de memoria **y** 1024 direcciones de E/S. Ventaja de la mapeada: se puede usar todo el repertorio de instrucciones de memoria; desventaja: consume espacio de direcciones de memoria. Las dos se usan.

**Mano (3.ª ed.), sec. 11-2, p. 390–391.** En la E/S aislada la CPU, al ejecutar una instrucción de entrada o salida, pone la dirección en las líneas comunes y activa *I/O read* o *I/O write*; al acceder a memoria activa *memory read* o *memory write*. En la mapeada no hay instrucciones específicas de E/S y las direcciones asignadas a registros de interfaz no pueden usarse para palabras de memoria.
:::

::: examen
Esta comparación se preguntó en el **Examen de julio de 2019, Pregunta 3** y en el **Segundo parcial de 2025, Pregunta 3 a)**. Ver la sección de ejercicios resueltos al final del capítulo.
:::


Estas memorias especiales de los controladores de E/S se llaman genéricamente registros. Normalmente un controlador de E/S tiene un conjunto relativamente pequeño de registros para implementar el intercambio de información con la CPU. Una excepción a esta regla la constituyen los controladores de video que por requerir grandes volúmenes de información necesitan espacios de direcciones amplios. Esto representa alguna dificultad de implementación en las arquitecturas Intel (porque el espacio de direcciones reservado a E/S es pequeño) por lo que en los PCs se adoptó una estrategia de mapeo de las memorias de video en el espacio de direcciones de memoria de la CPU (en vez de utilizar el espacio de E/S).

Una propiedad interesante de los registros de E/S es que aún en el caso que se accedan como memoria, no se comportan como memoria, pudiendo tener comportamientos bien diferentes tales como:

- **sólo lectura:** el registro solo puede ser leído y si se escribe en él no se logra ningún efecto (es decir si luego de escribir se lee, lo que se lee no es lo que se escribió).

- **sólo escritura:** el registro solo puede ser escrito y si se lee se obtiene un resultado impredecible (los datos que se leen pueden ser cualquier cosa).

- **lectura/escritura independiente:** en este caso se tienen dos registros diferentes, uno de sólo lectura y otro de sólo escritura accesibles en la misma dirección de E/S. Por lo que si bien se puede escribir y leer en la misma dirección, las posiciones de memoria accedidas son separadas e independientes, por lo que, obviamente, lo que se escribe no puede ser leído posteriormente.

- **lectura/escritura normal:** estos registros de E/S se comportan como una posición de memoria normal, lo que se escribe puede ser leído más tarde

::: docente
**"El comportamiento de los registros de E/S es bastante siniestro"** (Teórico 2022, clase 16, 01:36:14–01:46:22). Aunque el espacio sea compartido con la memoria, estos registros no se comportan como memoria. El caso más traicionero es el de lectura y escritura independientes: en la misma dirección hay dos registros físicamente separados, uno se activa al leer y otro al escribir, así que lo que se lee tiene sentido (lo puso el controlador) pero no es lo que se escribió. Por eso hay que conseguir la hoja de especificación del controlador, con el mapa de direcciones y el tipo de cada registro.
:::


Otra característica importante a tener en cuenta cuando se accede a E/S es que muchas veces hay bits que no están definidos, por lo que al leerlos juntos en un byte o una palabra pueden tomar cualquier valor, con lo que la comparación del contenido del byte ó

<!-- Nota 15, p. 16 -->

palabra con valores debe hacerse mediante el uso de máscaras (haciendo el AND bit a bit con un valor que tenga en uno aquellos bits que nos interesan, de forma que el resultado tenga únicamente en cuenta los bits que sí están definidos ó aquellos que nos interesan en cada momento). Algo similar ocurre al escribir, en algunos registros determinados bits que no están definidos deben, de todos modos, escribirse en un valor determinado (0 ó 1).

La cantidad de registros y su función dependen fuertemente de cada controlador y de la aplicación que tenga el mismo (no es igual un controlador de comunicaciones que uno de video). De todos modos hay algunos registros característicos que están presentes en muchos de ellos:

- **Datos Entrada:** este registro contiene un dato destinado a la CPU, proveniente del periférico, del propio controlador o de la línea de comunicaciones.




- **Datos Salida:** este registro contiene un dato proveniente de la CPU y destinado al periférico, al propio controlador o a la línea de comunicaciones.

- **Estado:** este registro contiene bits que indican el estado del controlador en sí mismo o del periférico que controla (ej: si hay un dato en el registro de entrada, si está libre el registro de salida, si hay un pedido de interrupción pendiente, si hay alguna condición de error en el controlador ó el periférico, etc).

- **Control:** este registro contiene bits que le indican al controlador de E/S ó al periférico realizar determinada acción (ej: ponerse en línea, reiniciarse, que lea el dato del registro de salida, etc). En algunos controladores de E/S antiguos también se controlaban qué registros eran accesibles en cada momento en una dirección de E/S específica (por ejemplo se implementaban stacks de registros y con un bit del registro de control se hacía el “push” y con otro el “pop”).

::: docente
**Tipos típicos y máscaras** (Teórico 2022, clase 16, 01:41:18–01:48:57). Los registros de datos de entrada suelen ser de solo lectura; los de datos de salida, de solo escritura; los de estado, de solo lectura, y los de control, de solo escritura. Estado y control se codifican **a nivel de bits** (un bit indica si hay papel, otro enciende un motor). Por eso en todos los problemas de E/S aparece la manipulación de bits con máscaras: para leer un bit, AND con una máscara que deje solo ese bit; para prenderlo, OR; para apagarlo, AND con la máscara negada. "Recuerden eso y practiquen."
:::


### 15.6 Arquitectura de E/S y Buses de un PC

La arquitectura de buses de los Computadores Personales (PCs) ha evolucionado con el tiempo. En un inicio (etapa del Bus ISA) el esquema era básicamente el que hemos venido considerando: la CPU directamente conectada a la memoria y a la E/S.

Con la aparición del bus PCI en 1993 y el bus AGP en 1997 la topología cambió y la mayor complejidad del sistema de memoria y la necesidad de un mejor manejo del DMA (Direct Memory Access) llevó a la aparición de dos controladores con funciones especializadas: el “Northbridge” que se encarga del control de los accesos a la memoria y de los buses especializados (como el AGP) y el “Southbridge” responsable del control de los demás buses y periféricos.

<!-- Nota 15, p. 17 -->

El esquema es:

![](figuras/n15/img-017-008.png){width=55%}

A partir de 1999 (chipset i810), Intel introduce cambios y deja de utilizar el PCI como “bus central” del sistema, buscando lograr mejores velocidades de transferencia entre los distintos componentes. De allí que reemplaza la terminología “northbridge” y “southbridge” por la de “hubs”: MCH (Memory Controller Hub = Northbridge) y ICH (IO Controller Hub = Southbridge).

Estos dos controladores están inicialmente unidos por el “Hub Link Bus”, actualmente reemplazado por el DMI (Direct Media Interface). Otra característica importante de este re-diseño es que desaparece el ISA Bus, y las conexiones con dispositivos de baja velocidad (el Super IO y el Firmware = BIOS) se hacen a través de un nuevo bus: el LPC (Low Pin Count).

<!-- Nota 15, p. 18 -->

La tendencia a partir de 2007 fue eliminar el uso de los buses AGP y PCI y basar toda la E/S en el bus PCI-Express (PCI-e). Esta tendencia aparece asociada al desarrollo de los “chipsets” vinculados a los procesadores “Core 2” de Intel.

Por ejemplo en la figura siguiente se observa el esquema de bloques del “chipset” P45 de Intel.

![](figuras/n15/img-018-009.png){width=60%}

<!-- Nota 15, p. 19 -->

A su vez en la arquitectura de los procesadores “Core i5/i7” se coloca el MCH dentro de la CPU.

![](figuras/n15/img-019-010.png){width=50%}

En el caso del Core i5 se busca un diseño simple de bajo costo, realizable con básicamente dos chips: la CPU y un PCH (Platform Controller Hub) que reemplaza al ICH.

![](figuras/n15/img-019-011.png){width=50%}

<!-- Nota 15, p. 20 -->

Para el Core i7 se busca un diseño de alta performance con un IOH (Input Output Hub) destinado en exclusivo para los dispositivos de muy altos requerimientos de transferencia de datos, como los controladores gráficos.

![](figuras/n15/img-020-013.png){width=50%}

## Método

### Contestar "aislada o mapeada en memoria"

::: metodo
1. Decir **cómo se comunica** la CPU con un controlador: leyendo y escribiendo sus **registros** (datos de entrada, datos de salida, estado y control), que son posiciones especiales accesibles para la CPU.
2. **E/S aislada** (espacio propio): hay un espacio de direcciones reservado para la E/S y se accede con instrucciones específicas, **IN** y **OUT**, que activan señales propias del bus de control (*I/O_Read*, *I/O_Write*). Ejemplo: Intel (8086).
3. **E/S mapeada en memoria** (espacio compartido): los registros se acceden como posiciones de memoria, con **cualquier instrucción de acceso a memoria**; la misma dirección no puede usarse para memoria. Ejemplo: SPARC y la mayoría de los RISC.
4. Si piden comparar: la mapeada aprovecha todo el repertorio de instrucciones de memoria pero gasta espacio de direcciones; la aislada conserva todo el espacio de memoria pero tiene pocas instrucciones de E/S (Stallings, p. 228).
:::

### Leer y escribir bits de un controlador en C

En los problemas, la letra describe los puertos ("en el puerto `0x40`, de solo lectura, el bit 2 indica…"). El código usa `in(dirección)` y `out(dirección, valor)`.

::: metodo
1. **Definir una constante por puerto y una máscara por bit** que se use (`#define LISTO 0x04` es el bit 2).
2. **Leer un bit:** `(in(PUERTO) & MASCARA) != 0`. Nunca comparar el byte entero con un valor: los bits no definidos pueden valer cualquier cosa (Nota 15, 15.5.2).
3. **Prender un bit:** OR con la máscara. **Apagarlo:** AND con la máscara negada.
4. **Si el registro es de solo escritura, no se puede leer para modificarlo** (la lectura da un valor impredecible): se guarda una **copia en una variable global**, se modifica la copia y se escribe la copia entera.
:::

```c
#define ESTADO  0x40          // puerto de solo lectura
#define CONTROL 0x41          // puerto de solo escritura
#define LISTO   0x04          // bit 2 del registro de estado
#define MOTOR   0x20          // bit 5 del registro de control
#define SIRENA  0x80          // bit 7 del registro de control

byte copia_control = 0;       // copia del registro de solo escritura

int dispositivo_listo() {
    return (in(ESTADO) & LISTO) != 0;          // AND: queda solo el bit 2
}
void prender(byte bits) {
    copia_control = copia_control | bits;      // OR prende los bits pedidos
    out(CONTROL, copia_control);               // se escribe la copia entera
}
void apagar(byte bits) {
    copia_control = copia_control & ~bits;     // AND con la máscara negada apaga
    out(CONTROL, copia_control);
}
```

::: ojo
**Error típico:** `out(CONTROL, in(CONTROL) | MOTOR)` sobre un registro de solo escritura. Compila, pero lee basura y la vuelve a escribir. El código de arriba se probó con puertos simulados (`Proyecto/Verificaciones/Libro_15/mascaras_15.c`), incluido este error.
:::

## Ejercicios resueltos

### Ejercicio 15.A — Examen de julio de 2019, Pregunta 3

::: consigna
Explique cómo se realiza la comunicación de la CPU con los controladores de E/S y describa los dos tipos de arquitecturas de E/S respecto a la forma de acceso desde la CPU.
:::

::: {.solucion etiqueta="Solución oficial"}
La comunicación de la CPU con los controladores de E/S se realiza a través de posiciones de memoria especiales de estos dispositivos, que son accesibles también para la CPU. Existen dos tipos de arquitecturas de E/S respecto a la forma de acceso desde la CPU:

1. La CPU dispone de un espacio de direcciones reservado para la E/S, que es accedido por instrucciones especiales (in y out). Un ejemplo de este enfoque es la familia de procesadores Intel.
2. La CPU accede a los controladores de E/S como si se trataran de posiciones normales de memoria, utilizando para tales fines cualquier instrucción que acceda a memoria. Un ejemplo de este diseño es la familia de procesadores SPARC y otros diseños RISC.
:::

La solución oficial repite casi textualmente la Nota (15.5.2). Para una respuesta más completa se puede agregar que esas posiciones especiales son los **registros** del controlador (datos, estado y control).

### Ejercicio 15.B — Segundo parcial de 2025, Pregunta 3 (5 puntos)

::: consigna
a) Explique la diferencia entre acceso a controladores de E/S utilizando espacio de direccionamiento aislado y espacio de direccionamiento mapeado a memoria.

b) Desde el punto de vista del uso de la CPU, compare E/S por sondeo (polling) frente a E/S por interrupciones.
:::

::: {.solucion etiqueta="Solución oficial"}
a) En una CPU con espacio de direccionamiento aislado, la arquitectura cuenta con instrucciones especializadas para acceder a la E/S (típicamente IN y OUT). Estas instrucciones activan señales especiales del bus de control (IO_RD y IO_WR por ejemplo), los cuales permiten al resto del sistema identificar que se está realizando un acceso de E/S. Por el contrario, si se utiliza un espacio de direccionamiento mapeado a memoria, la CPU utiliza las mismas instrucciones de acceso a memoria para leer o escribir de E/S. Si la dirección elegida está mapeada a un puerto de E/S se lee de ahí, de lo contrario se lee desde memoria.

b) Con respecto al uso de la CPU, la técnica de polling es sumamente costosa, ya que requiere que la CPU constantemente esté consultando a la E/S por el estado de sus registros, hasta que eventualmente estos cambian y la CPU reacciona en consecuencia. Al utilizar interrupciones, el controlador de E/S tiene un mecanismo para avisar a la CPU cuando exista un nuevo dato para leer/escribir, con lo cual la CPU puede realizar otras tareas mientras espera la interrupción. En términos del uso de la CPU, el control de E/S mediante interrupciones es mucho más eficiente.
:::

La parte b) se desarrolla en el capítulo 16.

## Resumen del capítulo

| Concepto | Lo esencial |
|---|---|
| Bus | Líneas de **dirección** (qué se accede), **datos** (lo que se transfiere) y **control** (lectura/escritura, reloj, pedido y concesión del bus, interrupción) |
| Especificación de un bus | Mecánica (conectores), eléctrica (niveles, bits, *timing*, reloj) y protocolo de comunicaciones |
| Bus simple | Maestro–esclavo: un solo maestro (la CPU); los esclavos esperan por *polling* o avisan con una interrupción |
| Bus inteligente | Cualquier entidad puede ser maestro (*bus mastering*); arbitraje **centralizado** (jerárquico: *bus request* / *bus grant*) o **distribuido** (equitativo) |
| Interno / externo | Según la "frontera" del sistema: bus de memoria (interno); SCSI, USB (externos) |
| Buses de expansión | ISA (16 bits, 8 MHz), MCA, EISA, VLB, PCI (33/66 MHz), AGP, PCI Express (serie, *lanes* x1…x16) |
| Controlador de E/S | La parte del periférico que tiene su inteligencia; puede estar en la computadora, en el periférico o repartido; se conecta directo, con *bridge*, interfaz o adaptador |
| Acceso | **Aislado** (IN/OUT, Intel) o **mapeado en memoria** (instrucciones de memoria, SPARC/RISC) |
| Registros | Datos de entrada, datos de salida, estado y control; pueden ser solo lectura, solo escritura, lectura/escritura independiente o normal |
| Bits | Bits no definidos: comparar con **máscaras** (AND); prender con OR; apagar con AND negado |
| PC | Northbridge/Southbridge → MCH/ICH (desde 1999, i810) → todo PCI Express (2007) → MCH dentro de la CPU (Core i5/i7, PCH, IOH) |

## Fuentes del capítulo

- **Nota:** *Notas de Teórico: Entrada/Salida*, versión 4.4, 2026 (`Material_Curso/Temario/12_Entrada_Salida_e_Interrupciones/Notas_15_Entrada_y_Salida_2026_v4.4.pdf`), completa. Las fotografías y diagramas de bloques de Intel son los de la Nota, con los créditos que indica.
- **Clase:** Teórico 2022, clase 16 "Entrada y salida" (OpenFING), transcripción en `Material_Curso/OpenFING/Teorico_2022/2022_clase_16_entrada_y_salida.md`, con las marcas de tiempo citadas en cada recuadro.
- **Libros:** Mano, *Computer System Architecture*, 3.ª ed., sec. 11-2, p. 388–391; Stallings, *Computer Organization and Architecture*, 8.ª ed., sec. 7.3, p. 227–228 (páginas impresas; en el PDF, +23).
- **Programa:** Objetivos de aprendizaje 2026 (`Material_Curso/General/ObjetivosdeaprendizajeArquitectura2026.pdf`), sección E/S e Interrupciones.
- **Evaluaciones:** `solExAC201907.pdf` (Pregunta 3) y `solSegundoParcialAC2025.pdf` (Pregunta 3), con sus soluciones oficiales; `solPrimerParcial2022.pdf` y `solParcial2023.pdf` (Pregunta 3).
