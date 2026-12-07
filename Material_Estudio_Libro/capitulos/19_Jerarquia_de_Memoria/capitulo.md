# Capítulo 19 · Jerarquia de Memoria {#cap-19}

::: pendiente
**Base convertida automáticamente (segunda extracción); cotejo visual pendiente.** No equivale a una transcripción certificada ni a un capítulo enriquecido.
:::

## Fuente 1: Notas_19_Jerarquia_de_Memoria_2026_v4.5

Origen: Material_Curso/Temario/13_Jerarquia_de_Memoria/Notas_19_Jerarquia_de_Memoria_2026_v4.5.pdf (blob f2f2c87df9a06948186d83d9af35e6b15c4bdc6e).

### Página PDF 1 {#nota-19-n01-p001}

[Referencia visual de la página original](verificaciones/paginas/19-n01-p001-pagina.jpg)

Arquitectura de Computadoras
 
                                                
 
                                                                                        
 
 Notas de Teórico

Departamento de Arquitectura            Instituto de Computación

Universidad de la República

Montevideo - Uruguay

Notas de  Teórico

Jerarquía de Memoria

Arquitectura de Computadoras

(Versión 4.5 - 2026)

Instituto de Computación - Facultad de Ingeniería - UDELAR
1

### Página PDF 2 {#nota-19-n01-p002}

[Referencia visual de la página original](verificaciones/paginas/19-n01-p002-pagina.jpg)

Arquitectura de Computadoras
 
                                                
 
                                                                                        
 
 Notas de Teórico

19
JERARQUÍA DE MEMORIA

19.1
Introducción

Este capítulo está dedicado al análisis de los distintos niveles de memoria existentes 
en un computador, con especial énfasis en los sistemas de “cache”.

19.2
Justificación Tecnológica

Históricamente siempre existió un compromiso de diseño en los sistemas de 
memoria: las memorias rápidas son más costosas que las memorias más lentas. Por tanto 
un diseño equilibrado es aquel que combina en su justa medida memorias de un tipo y de 
otro. Este diseño debe, además, lograr la mejor relación entre el coste del sistema y su 
rendimiento (capacidad de proceso).

La solución a este problema es el concepto de jerarquía de memoria. Esta jerarquía 
básicamente establece un orden en función de la capacidad de memoria y su velocidad. La 
mayor jerarquía la tiene la memoria más rápida (y por tanto menor en tamaño, para 
mantener el coste acotado) y la menor la memoria más lenta (y por tanto más económica) y 
por ello más abundante.

![Recurso de la Nota, página PDF 2; pie pendiente de cotejo](diagramas/19-n01-p002-visual-01.png)

Velocidad

Velocidad

Tamaño (Bytes)

Tamaño (Bytes)

1ns

1ns

Registros

Registros

100s

100s

Cache L1

Cache L1

1ns

1ns

Ks

Ks

10ns

10ns

Cache L2

Cache L2

Ms

Ms

100ns

100ns

Gs

Gs

Memoria Principal (RAM)

Memoria Principal (RAM)

10ms

10ms

Memoria Secundaria (Disco)

Memoria Secundaria (Disco)

100Gs

100Gs

10s

10s

Memoria Terciaria (Cinta)

Memoria Terciaria (Cinta)

Ts

Ts

Cuanto más descendemos en la jerarquía de memoria, más económica (y por tanto 
más abundante) es la memoria. Por ejemplo en la actualidad una memoria DRAM de 8 
Gbytes utilizada como memoria principal cuesta unos U$S 20, es decir unos 2.5 U$S / 
GByte. Un disco de 1 TByte cuesta del orden de U$S 100, es decir unos 0,1 U$S / GByte. 
Aquí vemos que en materia de precio por capacidad de almacenamiento el disco le lleva 
una ventaja de 25 a 1 a la memoria RAM. Si lo miramos en velocidad de acceso el disco es 
100000 veces más lento.

Instituto de Computación - Facultad de Ingeniería - UDELAR
2

### Página PDF 3 {#nota-19-n01-p003}

[Referencia visual de la página original](verificaciones/paginas/19-n01-p003-pagina.jpg)

Arquitectura de Computadoras
 
                                                
 
                                                                                        
 
 Notas de Teórico

Históricamente la memoria SRAM (construida con tecnología de flip-flops) es miles 
de veces más cara que la DRAM por unidad de volumen, y por eso se utiliza solamente en 
la memoria caché (típicamente integrada en la CPU), y/o en diseños específicos de 
sistemas embebidos o especializados (por ejemplo en telecomunicaciones). Es decir 
construir computadoras con memoria principal basada en tecnología SRAM es 
económicamente inviable.

Por otra parte en la década de los 90 del siglo pasado las tecnologías utilizadas para 
implementar tanto la lógica de los procesadores como la de las memorias eran bastante 
similares en materia de la frecuencia de trabajo. Sin embargo la frecuencia de trabajo de la 
lógica empezó a aumentar a un ritmo mayor que la de la memoria (en particular los circuitos 
de memoria utilizados para la memoria RAM principal).

![Recurso de la Nota, página PDF 3; pie pendiente de cotejo](ilustraciones/19-n01-p003-visual-01.png)

Si bien en la última década la tecnología de memoria logró, por lo menos, no seguir 
perdiendo terreno, esto se debió básicamente a una ralentización del crecimiento de la 
frecuencia de trabajo de la lógica de los procesadores, motivada por ciertas barreras físicas 
difíciles de pasar con la tecnología de fabricación de circuitos integrados actualmente 
utilizada.

Este fenómeno de diferencia notoria en las frecuencias de trabajo fue la que llevó a 
la necesidad de mejorar y ampliar el uso de las memorias cache (tipo de memoria que 
desarrollaremos más adelante) y de hecho se pasó de una sola memoria de este tipo a 
tener dos (L1 y L2) y hasta tres niveles (L1, L2 y L3), como forma de mejorar el rendimiento 
de las computadoras sin elevar excesivamente el costo.

19.3
Principio de Localidad

La organización jerárquica de la memoria se basa en una característica que poseen 
la mayoría de los programas (al menos dentro de ciertos límites). Esta propiedad se

Instituto de Computación - Facultad de Ingeniería - UDELAR
3

### Página PDF 4 {#nota-19-n01-p004}

[Referencia visual de la página original](verificaciones/paginas/19-n01-p004-pagina.jpg)

Arquitectura de Computadoras
 
                                                
 
                                                                                        
 
 Notas de Teórico

denomina principio de localidad.

El principio de localidad establece que los programas acceden a una porción 
relativamente reducida del espacio de direcciones en un determinado lapso de tiempo.

El principio tiene dos variantes:


Localidad temporal:
 
  si un ítem es referenciado en determinado momento, es 
común que vuelva a ser referenciado poco tiempo después.


Localidad espacial:
 
  cuando un ítem es referenciado en determinado momento, 
es común que los ítems con direcciones “cercanas” también sean accedidos 
poco tiempo después.

Pensemos en las estructuras de control tipo bucle ó en el procesamiento de 
estructuras vectoriales o matriciales y veremos enseguida cómo se aplican estos principios. 
Por ejemplo en un “for” que recorra los elementos de un array tenemos por un lado que las 
instrucciones dentro del bucle del “for” van a ser referenciadas una y otra vez, cada cierto 
tiempo, mientras la cuenta no llegue al límite. Del mismo modo el dato que está a 
continuación del actual será utilizado luego (suponiendo que el array se recorre de a un 
elemento por vez). En este ejemplo se cumplen ambas variantes del principio de localidad.

¿Cómo aprovechamos el principio de localidad en la jerarquía de memoria? Lo 
hacemos manteniendo los datos “recientemente accedidos” en las jerarquías altas, más 
cerca de quien los consume (la CPU). También moviendo bloques de memoria contiguos 
hacia las jerarquías más altas. Con lo primero se apuesta a la localidad temporal, con lo 
segundo a la localidad espacial.

El principio de localidad es aplicado por distintos actores dentro de un sistema:


registros <> memoria: lo aplica el compilador ó el programador de bajo nivel

memoria cache <> memoria: lo aplica el hardware

memoria <> disco: lo aplica el sistema operativo (memoria virtual) ó el 
programador (archivos)

19.4
Términos utilizados en Jerarquía de Memoria

Hay una serie de términos que se utilizan cuando se habla de jerarquía de memoria.

Hit

Se dice que ocurre un hit cuando un objeto de información se encuentra en el lugar 
de la jerarquía donde se lo está buscando.

Miss

Se dice que ocurre un miss cuando el elemento de información no es encontrado en 
el lugar de la jerarquía donde se lo está buscando. En este caso es necesario ir a buscar el 
objeto a un nivel de jerarquía inferior.

Hit Rate

Es la tasa de acierto de encontrar un elemento de información en el lugar de la 
jerarquía en que se lo busca.

Instituto de Computación - Facultad de Ingeniería - UDELAR
4

### Página PDF 5 {#nota-19-n01-p005}

[Referencia visual de la página original](verificaciones/paginas/19-n01-p005-pagina.jpg)

Arquitectura de Computadoras
 
                                                
 
                                                                                        
 
 Notas de Teórico

Miss Rate

Es la tasa de fallos en encontrar un elemento de información en el lugar buscado (y 
coincide con 1 – Hit Rate).

Hit Time

Tiempo de acceso promedio en el nivel de jerarquía considerado (donde se da el 
hit).

Miss Penalty

Tiempo de acceso promedio adicional requerido para acceder al elemento de 
información en el nivel de jerarquía inferior. Típicamente ocurre que Hit Time << Miss 
Penalty.

Tiempo promedio de acceso a memoria

Si consideramos el nivel de jerarquía “memoria caché” podemos establecer que el 
tiempo promedio de acceso a memoria (es decir a elementos de información almacenados 
en la memoria principal de la computadora) cumple la relación:

Tiempo promedio de acceso a memoria = Hit Time + Miss Rate * Miss Penalty

19.5
Rendimiento de la Memoria

La velocidad de acceso a los elementos de información, incluyendo las instrucciones 
de los programas, condiciona la capacidad de proceso de las computadoras. Es por esto 
que el rendimiento del sistema de memoria tiene un impacto significativo sobre el 
rendimiento general.

Los sistemas de memoria tienen distintos parámetros que tienen relación con su 
capacidad de movilizar elementos de información:

Tiempo de Acceso: es el tiempo que transcurre entre que la dirección se presenta 
estable y los datos pueden ser manipulados en forma confiable. Puede haber diferencias 
entre el tiempo de acceso de lectura y el de escritura.

Tiempo de Ciclo: es el tiempo mínimo que debe pasar entre un acceso y el siguiente 
(las memorias requieren de un cierto tiempo de recuperación antes de poder iniciar un 
nuevo ciclo de acceso). Es la suma del tiempo de acceso más el de recuperación.

Tasa de Transferencia: es la velocidad de movimiento de datos de la memoria.

La tasa de transferencia está afectada por el tiempo de acceso y por el tiempo de 
ciclo, ya que ambos condicionan la velocidad con que los datos pueden ser obtenidos. Para 
mejorar la tasa se puede trabajar sobre la arquitectura del sistema de memoria.

Instituto de Computación - Facultad de Ingeniería - UDELAR
5

### Página PDF 6 {#nota-19-n01-p006}

[Referencia visual de la página original](verificaciones/paginas/19-n01-p006-pagina.jpg)

Arquitectura de Computadoras
 
                                                
 
                                                                                        
 
 Notas de Teórico

Si partimos de la configuración básica:

![Recurso de la Nota, página PDF 6; pie pendiente de cotejo](diagramas/19-n01-p006-visual-01.png)

CPU

Memoria

Una primera aproximación al problema de mejorar la tasa de transferencia es 
aumentar la cantidad de bits que se pueden transferir en cada momento. La tasa de 
transferencia en definitiva es la cantidad de palabras por segundo que se puede transferir. 
Cuanto más grande sea la palabra (en bits) mayor será la tasa de transferencia.

![Recurso de la Nota, página PDF 6; pie pendiente de cotejo](diagramas/19-n01-p006-visual-02.png)

CPU

Memoria

Otra aproximación ataca el problema del tiempo de recuperación de la memoria (que 
forma parte del tiempo de ciclo), solapándolo con el tiempo de acceso, utilizando la técnica 
denominada de “entrelazado” (interleaved) que consiste en separar la memoria en bancos 
que puedan ser accedidos en forma independiente.

![Recurso de la Nota, página PDF 6; pie pendiente de cotejo](diagramas/19-n01-p006-visual-03.png)

CPU

CPU

0
0

0
0

Memoria 2
Memoria 1

Memoria 2
Memoria 1

Instituto de Computación - Facultad de Ingeniería - UDELAR
6

### Página PDF 7 {#nota-19-n01-p007}

[Referencia visual de la página original](verificaciones/paginas/19-n01-p007-pagina.jpg)

Arquitectura de Computadoras
 
                                                
 
                                                                                        
 
 Notas de Teórico

En este caso se muestra un entrelazado con dos bancos de memoria. El número de 
bancos de memoria puede ser mayor.

En el entrelazado se organizan los bancos de memoria de modo que tengan un 
ancho similar a la unidad de transferencia entre la CPU y la memoria y de modo que dos 
unidades de transferencia contiguas a nivel de direcciones estén en bancos independientes.

De esta manera se pueden iniciar operaciones de lectura ó escritura sobre 
direcciones contiguas sin necesidad de esperar el tiempo de recuperación de la memoria, 
como muestra el siguiente diagrama:

![Recurso de la Nota, página PDF 7; pie pendiente de cotejo](ilustraciones/19-n01-p007-visual-02.png)

En el ejemplo supusimos que el tiempo de recuperación coincide con el tiempo de 
acceso, con lo que el entrelazado cumple el objetivo en forma óptima. Naturalmente esto no 
tiene por qué ser así, en cuyo caso tendríamos penalizaciones provocadas por el tiempo  de 
recuperación como se muestra en el siguiente diagrama:

![Recurso de la Nota, página PDF 7; pie pendiente de cotejo](ilustraciones/19-n01-p007-visual-01.png)

En general lo que debemos hacer para diseñar un buen sistema de entrelazado es 
analizar la relación entre los tiempos. Para el caso de este segundo ejemplo, el óptimo se 
logra con un entrelazado con 4 (cuatro) bancos:

![Recurso de la Nota, página PDF 7; pie pendiente de cotejo](ilustraciones/19-n01-p007-visual-03.png)

Instituto de Computación - Facultad de Ingeniería - UDELAR
7

### Página PDF 8 {#nota-19-n01-p008}

[Referencia visual de la página original](verificaciones/paginas/19-n01-p008-pagina.jpg)

Arquitectura de Computadoras
 
                                                
 
                                                                                        
 
 Notas de Teórico

19.6
Memoria Caché

19.6.1 Introducción

La memoria caché es una memoria de tamaño reducido, de alta velocidad, que se 
coloca entre la memoria principal y la CPU. Utilizando el principio de localidad mantiene 
copias de los bloques de memoria principal más accedidos, de manera que cuando la CPU 
requiere una palabra que está en uno de los bloques almacenados en la memoria caché, el 
requerimiento es satisfecho desde la memoria caché, con un tiempo de acceso mucho 
menor que si debiera ser satisfecho desde la memoria principal.

![Recurso de la Nota, página PDF 8; pie pendiente de cotejo](diagramas/19-n01-p008-visual-01.png)

CPU

Transferencia de Palabras

Memoria

Cache

Transferencia de Bloques

Memoria
Principal

Desde la memoria cache se accede a la memoria principal en bloques de k palabras 
(normalmente k > 1). Cuando un bloque es leído desde memoria se almacena en una línea 
de la cache.

La lógica de funcionamiento de la memoria cache es la que se esquematiza en el 
siguiente diagrama de flujo:

Instituto de Computación - Facultad de Ingeniería - UDELAR
8

### Página PDF 9 {#nota-19-n01-p009}

[Referencia visual de la página original](verificaciones/paginas/19-n01-p009-pagina.jpg)

Arquitectura de Computadoras
 
                                                
 
                                                                                        
 
 Notas de Teórico

![Recurso de la Nota, página PDF 9; pie pendiente de cotejo](diagramas/19-n01-p009-visual-01.png)

Comienzo

Se recibe 
pedido de 
lectura de 
una palabra

La 
palabra 
está en 
cache?

No

Se lee el 
bloque de 
memoria que 
tiene la palabra

Si

Se elige una

linea de la 
cache para 
alojar el bloque

Se entrega la

Se transfiere

Se entrega la

palabra a la 
CPU desde la

el bloque

palabra a la

hacia la

CPU

cache

cache

Fin

En definitiva si cuando la CPU requiere una palabra de memoria (para lectura) 
ocurre un “hit” en la memoria de mayor jerarquía (la cache) entonces el requerimiento se 
satisface desde dicha memoria, con un menor tiempo de acceso. Si por el contrario ocurre 
un “miss”, se dispara un mecanismo por el cual se trae desde la memoria el bloque que 
contiene la palabra buscada para simultáneamente escribirlo en la línea de la memoria 
cache que corresponda y entregar la palabra solicitada a la CPU.

En realidad luego veremos que es un poco más complejo el algoritmo, ya que al 
seleccionar una línea de la memoria cache para almacenar el bloque leído desde la 
memoria principal, puede significar la necesidad de escribir el contenido actual de la línea 
en el bloque de memoria principal correspondiente, dependiendo de la estrategia de “write” 
que se siga.

Notemos que cuando ocurre un “miss” (la palabra buscada no está en la memoria 
caché) al realizar la transferencia desde memoria principal del bloque entero que contiene la 
palabra buscada hacia la memoria cache, estamos aprovechando el principio de localidad 
ya que lo más probable es que el próximo requerimiento de acceso a la memoria sea una 
palabra próxima (seguramente la de la dirección siguiente), por lo que probablemente estará 
contenida en el bloque recién leído desde memoria. Es decir, luego de un “miss” lo más 
probable es que ocurra un “hit” por la estrategia de mover bloques (y no palabras) desde la

Instituto de Computación - Facultad de Ingeniería - UDELAR
9

### Página PDF 10 {#nota-19-n01-p010}

[Referencia visual de la página original](verificaciones/paginas/19-n01-p010-pagina.jpg)

Arquitectura de Computadoras
 
                                                
 
                                                                                        
 
 Notas de Teórico

memoria principal a la memoria cache.

19.6.2 Diseño de la Cache

En el diseño de un sistema de memoria cache hay que tomar una serie de 
decisiones sobre distintos aspectos que tienen impacto sobre su rendimiento, entendido 
como el porcentaje de “hits” respecto al total de accesos.

Primero haremos un repaso de todos estos aspectos para luego detenernos en 
aquellos que merecen una explicación con mayor detalle.

Tamaño

Uno de los elementos a considerar es el tamaño de la memoria cache. Ya sabemos 
que la memoria utilizada para este subsistema es un elemento comparativamente muy caro, 
por lo que siempre deberemos lograr un compromiso entre la cantidad de memoria cache y 
la cantidad de memoria principal.

Si bien el punto de equilibrio depende fuertemente del tipo de programas que se 
ejecuten en el sistema, existirá una cierta cantidad de memoria a partir de la cual el 
incremento del rendimiento obtenido no compensa el costo adicional de agregar más 
memoria cache. Actualmente la memoria cache se coloca en el propio “chip” del 
procesador, por lo cual también existe una limitante adicional: la cantidad de transistores 
disponibles en el circuito integrado es finita y compite con todos los demás sub-sistemas 
que deben ser construidos.

El estado del arte actual de los procesadores comerciales disponibles indica que se 
utilizan 3 niveles de cache: el L1 entre 32KB y 64KB por núcleo (en algunos diseños más), 
el L2 entre 256KB y 2MB por núcleo y el L3 (compartido entre los núcleos) entre 4MB y 
36MB, llegando a 96MB en algunos modelos. Si consideramos que una computadora actual 
suele tener 16GB y más de memoria, vemos que la relación entre el tamaño de la memoria 
principal y la cache (L3) es de 1000 a 1.

Función de Correspondencia (Mapping)

Este elemento de diseño determina cómo se asocia una cierta posición de memoria 
con su posible ubicación en la memoria cache. La memoria cache está formada por un 
cierto conjunto de líneas. En cada línea se puede almacenar un bloque de memoria. Por 
tanto la función de correspondencia establece para cada bloque de memoria cuáles son las 
líneas posibles de ser utilizadas en la cache para almacenarlo. La relación puede ser desde 
que cualquier línea de la cache puede recibir a un bloque dado de memoria (denominada 
correspondencia “completamente asociativa”) hasta que solo una línea determinada puede 
recibir un bloque dado (denominada correspondencia “directa”), pasando por que cierto 
conjunto de n líneas puede alojar un bloque dado (es la correspondencia “asociativa por 
conjuntos de n vías”).

Algoritmo de Sustitución

Al momento que ocurre un “miss” es necesario traer un nuevo bloque de la memoria 
principal a la cache. Para los casos en que hay más de un lugar posible de colocación del 
bloque (casos de correspondencia “totalmente asociativa” o “asociativa por conjuntos”) es 
necesario tener un algoritmo para seleccionar cuál de las líneas utilizar (y por tanto 
reemplazar su contenido en caso que no haya lugares libres, lo que va a ser la situación

Instituto de Computación - Facultad de Ingeniería - UDELAR
10

### Página PDF 11 {#nota-19-n01-p011}

[Referencia visual de la página original](verificaciones/paginas/19-n01-p011-pagina.jpg)

Arquitectura de Computadoras
 
                                                
 
                                                                                        
 
 Notas de Teórico

habitual).

Política de Escritura

Hasta ahora hemos analizado cómo se comporta la memoria cache en la operación 
de lectura, pero también debemos analizar qué pasa cuando la CPU escribe en la memoria.

En las operaciones de escritura (write) existen dos grandes estrategias: write 
through y write back. La primera (write through) implica que, de existir un hit, la operación 
de escritura se hace en la memoria cache y también en la memoria principal. En la segunda 
(write back) en el caso del hit la escritura se realiza solamente en la memoria cache.

Naturalmente la estrategia write back permite un mejor desempeño del sistema en 
escritura, pero tiene la complejidad adicional de determinar si es necesario actualizar la 
memoria principal con el contenido de una línea de cache que va a ser reemplazada como 
consecuencia de un miss, si es que el bloque tuvo algún cambio desde que se trajo a la 
cache. También tiene la tarea adicional de velar por la coherencia de la cache, aspecto 
que veremos más adelante.

Tamaño del bloque

Un aspecto que debe analizarse es el tamaño del bloque (y por tanto de la línea del 
cache). Para un tamaño de memoria cache dado, ¿qué conviene más? ¿una línea más 
grande o más cantidad de líneas?

En el primer caso por el principio de localidad la probabilidad de un hit luego de un 
miss aumenta, pero se puede sufrir ante cambios de contexto en ambientes de 
multiprogramación.

19.6.3 Función de Correspondencia Directa

Para ejemplificar los distintos tipos de función de correspondencia usaremos en 
todos los casos una memoria cache con un tamaño de 64 KBytes, con un tamaño de bloque 
de 4 Bytes, en una CPU de 24 bits de dirección (16 MBytes).

Como dijimos, en la función de correspondencia directa (Direct Mapping) a cada 
bloque de memoria se le asocia una única línea de cache. Dado que tenemos 16 MBytes de 
memoria, tenemos 16 MBytes / 4 Bytes = 4 M bloques (4 M = 222). Por su parte tenemos 64 
KBytes / 4 Bytes = 16 K líneas (16 K = 214). Esto significa que hay 28 bloques de memoria 
que tienen la misma línea de cache asignada en la función de correspondencia.

Para implementar la función se distinguen tres campos en una dirección dada:

Tag: es el campo que identifica cuál de los posibles bloques está en cada línea. Son 
los bits más significativos de la dirección. Tiene 8 bits de largo para el ejemplo propuesto.

Línea ó Slot: son los bits que identifican la línea asociada con el bloque. En el caso 
del ejemplo son 14 bits (que identificaremos con la letra r).

Byte o Palabra: son los bits menos significativos de la dirección e identifican al byte 
o a la palabra individual dentro de la línea de cache o el bloque de memoria. Para el caso 
son 2 bits (en general w bits).

![Recurso de la Nota, página PDF 11; pie pendiente de cotejo](diagramas/19-n01-p011-visual-01.png)

| TAG | LINEA | BYTE |
| --- | --- | --- |
| 23 16 15 2 1 0 |  |  |

[Datos CSV](tablas/19-n01-p011-tabla-01.csv)

23
16 15
2
1
0
TAG
LINEA
BYTE

Instituto de Computación - Facultad de Ingeniería - UDELAR
11

### Página PDF 12 {#nota-19-n01-p012}

[Referencia visual de la página original](verificaciones/paginas/19-n01-p012-pagina.jpg)

Arquitectura de Computadoras
 
                                                
 
                                                                                        
 
 Notas de Teórico

Un bloque de memoria está identificado por el TAG y la LÍNEA (22 bits en el 
ejemplo, que identificaremos con la letra s). Dada una Dirección se determina el Bloque 
como Dirección / Tamaño de Línea. A partir del Bloque se determina la Línea del cache 
con la fórmula Bloque % Cantidad de Líneas de la cache. El Tag se calcula como Bloque / 
Cantidad de Líneas de cache.

Por tanto la correspondencia directa determina en qué línea del cache se puede 
almacenar cada bloque de memoria. Si m = cantidad de líneas de cache y B = número total 
de bloques de memoria (que es 2s), queda:

![Recurso de la Nota, página PDF 12; pie pendiente de cotejo](diagramas/19-n01-p012-visual-02.png)

| Línea de Cache | Bloque contenido |
| --- | --- |
| 0 | 0, m, 2m, 3m…B-m |
| 1 | 1,m+1, 2m+1…B-m+1 |
| ………. | …………………………………… |
| m-1 | m-1, 2m-1,3m-1…B-1 |

[Datos CSV](tablas/19-n01-p012-tabla-01.csv)

Línea de Cache Bloque contenido

0
0, m, 2m, 3m…B-m 
1
1,m+1, 2m+1…B-m+1 
……….
……………………………………
m-1
m-1, 2m-1,3m-1…B-1

Como vemos en la tabla, dado un bloque de memoria cualquiera existe solamente 
una línea de cache en la que puede almacenarse. Para mayor claridad veamos un 
esquema:

![Recurso de la Nota, página PDF 12; pie pendiente de cotejo](ilustraciones/19-n01-p012-visual-01.png)

Con los r bits selecciono la única línea de la memoria cache en que puede estar el 
bloque de memoria. En esa línea además del bloque está almacenado el tag 
correspondiente al bloque. Entonces para determinar si hay un hit, comparo el tag 
almacenado con los bits de tag de la dirección. Si coinciden tengo un hit y la lectura la hago 
desde la memoria cache, usando los bits w para seleccionar la palabra dentro del bloque. 
En caso contrario debo ir a la memoria principal.

En la figura siguiente se muestra un ejemplo, mostrando los contenidos de la 
memoria principal y las líneas de la memoria cache:

Instituto de Computación - Facultad de Ingeniería - UDELAR
12

### Página PDF 13 {#nota-19-n01-p013}

[Referencia visual de la página original](verificaciones/paginas/19-n01-p013-pagina.jpg)

Arquitectura de Computadoras
 
                                                
 
                                                                                        
 
 Notas de Teórico

![Recurso de la Nota, página PDF 13; pie pendiente de cotejo](ilustraciones/19-n01-p013-visual-01.png)

Una forma de ver esta forma de correspondencia es que cada región de memoria 
principal de tamaño igual a la memoria cache puede estar contenida completamente en la 
memoria cache. Pero dos bloques ubicados en regiones distintas, separados por un múltiplo 
del tamaño de la memoria cache competirán por la misma línea de la cache.

La principal ventaja de esta función de correspondencia es su simplicidad y por tanto 
su bajo costo de implementación. La desventaja es que un programa que se mueva por 
regiones de memoria muy distantes, posiblemente genere una gran cantidad de misses 
repercutiendo negativamente en el rendimiento de la memoria.

19.6.4 Función de Correspondencia Completamente Asociativa

En este caso la función de correspondencia (denominada Fully Associative en 
inglés) vincula un bloque de memoria con cualquier línea de la memoria cache. Es decir que 
un bloque dado puede estar en cualquier lugar de la cache.

Básicamente cada dirección de memoria se interpreta como un TAG y un BYTE o 
WORD. Cada TAG identifica en forma unívoca a un bloque de memoria dentro de la cache.

Instituto de Computación - Facultad de Ingeniería - UDELAR
13

### Página PDF 14 {#nota-19-n01-p014}

[Referencia visual de la página original](verificaciones/paginas/19-n01-p014-pagina.jpg)

Arquitectura de Computadoras
 
                                                
 
                                                                                        
 
 Notas de Teórico

23
2
1
0
BYTE
TAG

Para saber si un cierto bloque está o no en la memoria cache es necesario comparar 
los tags correspondientes a los bloques almacenados en todas las líneas de la cache. Y 
esto se debe hacer lo más rápido posible. De hecho en el mismo ciclo de reloj del acceso de 
memoria, ya que no tendría sentido implementar una memoria cache rápida que luego 
perdiera varios ciclos de reloj en la búsqueda del tag por cada acceso.

Para lograr esto se utilizan memorias especiales, denominadas memorias 
asociativas. Este tipo particular de memorias funciona de esta manera: si se le presenta un 
cierto dato a la entrada, devuelven a su salida el lugar de la memoria donde se encuentra 
almacenado ese dato (si es que está, naturalmente), o un dato asociado. Entonces en la 
memoria asociativa guardo el tag asociado con el contenido del bloque. Al “leer” la memoria 
asociativa presento el tag y la memoria me devuelve el bloque. También podría hacerlo con 
una memoria asociativa que me devuelva la dirección donde se encuentra el bloque dentro 
de otra parte de la memoria cache (en este caso “normal”).

El principal problema de este tipo de memorias es su alto costo de implementación.

Un esquema de funcionamiento de esta función de correspondencia se puede ver en 
la siguiente ilustración:

![Recurso de la Nota, página PDF 14; pie pendiente de cotejo](ilustraciones/19-n01-p014-visual-01.png)

Los bits de tag de la dirección deben compararse al unísono con todos los tags 
almacenados en la memoria cache. Esto se hace a través de la memoria asociativa 
descripta. Si hay un hit la palabra se lee desde la memoria cache, usando los bits w para 
seleccionar la palabra dentro del bloque.

En el siguiente ejemplo se ve el funcionamiento de la correspondencia totalmente 
asociativa con contenidos de la memoria principal y la memoria cache:

Instituto de Computación - Facultad de Ingeniería - UDELAR
14

### Página PDF 15 {#nota-19-n01-p015}

[Referencia visual de la página original](verificaciones/paginas/19-n01-p015-pagina.jpg)

Arquitectura de Computadoras
 
                                                
 
                                                                                        
 
 Notas de Teórico

![Recurso de la Nota, página PDF 15; pie pendiente de cotejo](ilustraciones/19-n01-p015-visual-01.png)

19.6.5 Función de Correspondencia Asociativa por Conjunto de N Vías

En este caso la función de correspondencia (N-way Set Associative en inglés) 
establece que cada bloque de memoria tiene asociado un conjunto de líneas de la memoria 
cache y puede estar almacenado en cualquiera de las líneas del conjunto. La cantidad de 
vías es la cantidad de líneas contenida en un conjunto. Ejemplo: una memoria cache 
asociativa por conjuntos de 4 vías tiene 4 líneas en cada conjunto. Un bloque dado podrá 
estar en cualquiera de las 4 líneas de su correspondiente conjunto.

En este caso para implementar la función de correspondencia se distinguen los 
siguientes campos en una dirección dada, suponiendo 2 vías:

Tag: es el campo que identifica cuál de los posibles bloques está en cada línea. Son 
los bits más significativos de la dirección. Tiene 9 bits de largo para el ejemplo propuesto.

Conjunto: son los bits que identifican al conjunto de líneas asociado con el bloque. 
En el caso del ejemplo son 13 bits (que identificaremos con la letra d).

Byte o Palabra: son los bits menos significativos de la dirección e identifican al byte 
o a la palabra individual dentro de la línea de cache o el bloque de memoria. Para el caso

Instituto de Computación - Facultad de Ingeniería - UDELAR
15

### Página PDF 16 {#nota-19-n01-p016}

[Referencia visual de la página original](verificaciones/paginas/19-n01-p016-pagina.jpg)

Arquitectura de Computadoras
 
                                                
 
                                                                                        
 
 Notas de Teórico

son 2 bits (en general w bits).

![Recurso de la Nota, página PDF 16; pie pendiente de cotejo](diagramas/19-n01-p016-visual-03.png)

| TAG | CONJUNTO | BYTE |
| --- | --- | --- |
| 23 15 14 2 1 0 |  |  |

[Datos CSV](tablas/19-n01-p016-tabla-01.csv)

23
15 14
2
1
0
BYTE
TAG
CONJUNTO

El esquema de funcionamiento de la memoria caché en este caso es:

![Recurso de la Nota, página PDF 16; pie pendiente de cotejo](ilustraciones/19-n01-p016-visual-01.png)

Y el ejemplo con datos queda:

![Recurso de la Nota, página PDF 16; pie pendiente de cotejo](ilustraciones/19-n01-p016-visual-02.png)

Instituto de Computación - Facultad de Ingeniería - UDELAR
16

### Página PDF 17 {#nota-19-n01-p017}

[Referencia visual de la página original](verificaciones/paginas/19-n01-p017-pagina.jpg)

Arquitectura de Computadoras
 
                                                
 
                                                                                        
 
 Notas de Teórico

En este tipo de función de correspondencia, con los bits d selecciono el conjunto de 
líneas donde podría estar almacenado el bloque. Una vez determinado el conjunto, 
entonces debo comparar al unísono todos los tags almacenados en ese conjunto de líneas 
con los bits de tag de la dirección (se hace por una memoria asociativa o por un circuito de 
comparación múltiple). Si hay coincidencia hay un hit y se lee desde la memoria cache.

19.6.6 Algoritmos de Sustitución

Cuando ocurre un miss y es necesario leer un nuevo bloque a la memoria cache, 
será necesario determinar qué línea ocupar, en caso que exista más de una posibilidad.

Para el caso de la función de correspondencia directa hay una sola línea posible por 
lo que este problema no existe. Pero para los casos de correspondencia totalmente 
asociativa o asociativa por conjuntos de n vías hay más de una posibilidad y se requiere 
definir la manera en que se determinará la selección.

Un aspecto a tener en cuenta cuando se piensa en estos algoritmos es que los 
mismos deben ser posibles de ser implementados en hardware, porque no pueden significar 
un impacto negativo en el rendimiento del sistema. Los algoritmos más utilizados son los 
siguientes:

Menos Recientemente Usado (LRU = Least Recently Used)

Este algoritmo selecciona para reemplazar, dentro de las líneas posibles, la que 
tenga el bloque que haya sido accedido hace más tiempo. Una implementación sencilla de 
este algoritmo para una memoria cache asociativa por conjuntos de 2 vías es usar un bit por 
línea (bit de uso) que indica cuál fue la última línea que se accedió. En cada acceso a un 
conjunto se actualizan los bits de ambas líneas del conjunto.

FIFO (First In First Out)

En este caso se selecciona la línea que contiene el bloque que haya sido traído 
primero desde la memoria principal (el más antiguo), sin importar si fue accedido ni cuántas 
veces lo fue. Una manera de implementar este algoritmo en hardware es mediante un buffer 
circular (con un puntero circular por conjunto que señala la línea a reemplazar que se 
actualiza en cada reemplazo).

Menos Frecuentemente Utilizado (LFU = Least Frequently Used)

Este algoritmo utiliza la cantidad de veces que han sido accedidos los bloques de las 
líneas candidatas a ser reemplazadas. Para su implementación se pueden utilizar 
contadores en cada línea. Se reemplaza la línea cuyo bloque haya sido accedido menos 
veces.

Random

El algoritmo random selecciona el bloque a reemplazar mediante una técnica 
aleatoria (normalmente pseudo-aleatoria por razones de implementación).

Instituto de Computación - Facultad de Ingeniería - UDELAR
17

### Página PDF 18 {#nota-19-n01-p018}

[Referencia visual de la página original](verificaciones/paginas/19-n01-p018-pagina.jpg)

Arquitectura de Computadoras
 
                                                
 
                                                                                        
 
 Notas de Teórico

19.6.7 Coherencia de la Cache

El problema de la coherencia de la cache es el que se genera por la necesidad de 
que el contenido de la cache y el de la memoria principal deben estar sincronizados en todo 
momento. Cuando existen situaciones que pueden provocar la pérdida del sincronismo es 
que nos enfrentamos al problema de la coherencia.

El problema se da básicamente por tres situaciones:

DMA con Write-Through: para optimizar los intercambios de datos entre los 
dispositivos de Entrada / Salida y la memoria principal se utilizan sistemas de acceso directo 
a memoria (DMA = Direct Memory Access). Estos sistemas permiten realizar transferencias 
en ambos sentidos, entre la E/S y la memoria, sin la intervención de la CPU. El problema de 
la coherencia aparece porque si bien cuando usamos política de escritura write-through la 
memoria principal está siempre actualizada respecto a los cambios producidos por la CPU, 
si ocurre una escritura en la memoria principal realizada por el DMA en un bloque que está 
almacenado también en la cache, quedarán fuera de sincronismo. La forma de solucionarlo 
es invalidando la entrada del cache, de forma que el próximo acceso al bloque por parte de 
la CPU produzca un miss y entonces se forzará la lectura del bloque nuevamente hacia la 
memoria cache. La técnica que implementa el monitoreo del sistema de memoria principal 
para determinar si hay un acceso por parte del DMA se denomina bus snooping.

DMA con Write-Back: cuando se tiene la política “write-back”, si la CPU realiza 
escrituras la cache queda expresamente des-sincronizada de la memoria principal, hasta 
que al momento de reemplazar el bloque el mismo se actualiza en memoria, como vimos. 
Por tanto en este caso el problema ocurre ya sea que el DMA quiera leer ó escribir en un 
bloque “cacheado”. La forma de resolución depende de si es una lectura del DMA (se 
necesita detener el DMA para proceder a actualizar la memoria con el contenido de la cache 
si es que ésta había cambiado) ó una escritura del DMA (en este caso se invalida la entrada 
del cache y el próximo acceso al bloque por parte de la CPU producirá un miss, en forma 
análoga al caso de write-through).

Sistemas multiprocesador: en los casos de sistemas con más de un procesador 
que comparten la misma memoria principal se dan los mismos problemas que con el DMA 
(solo que es un CPU el que lee o escribe en bloques de memoria almacenados en la cache 
de otro), los que se resuelven de la misma manera. Pero además se da uno adicional: para 
el caso de write-back se puede dar la situación que el mismo bloque de memoria esté 
simultáneamente en más de una cache. Si un CPU actualiza el bloque en su cache, esto 
implica que las copias del bloque que estén en las caches de otros CPUs quedarán 
desactualizadas. La solución en este caso es más compleja, ya que no alcanza con estar 
observando la actividad del sistema de memoria principal, es necesario tener un sistema de 
monitoreo cruzado entre todos los sub-sistemas de memoria cache de todos los 
procesadores.

Instituto de Computación - Facultad de Ingeniería - UDELAR
18
