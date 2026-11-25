---
id: "T08_2020_practico_10_ej03"
curso: "Arquitectura de Computadoras"
categoria: "por_tema"
tema_codigo: "T08"
tema: "Entrada/salida, interrupciones y DMA"
tipo: "practico_2020"
anio: 2020
numero: 14
titulo: "Práctico 10, ejercicio 3 — Interrupciones 8086 (escape de gas)"
anuncio_docente_2020: "Práctico 10, ejercicio 3"
duracion: "00:52:23"
fragmentos: 11
subtitulos: 668
palabras: 4992
fuente_vtt: "OpenFING/Practico_2020/vtt_originales/2020_practico_10_ej03.vtt"
archivo_jsonl: "OpenFING/Practico_2020/2020_practico_10_ej03_fragmentos.jsonl"
---

# Práctico 10, ejercicio 3 — Interrupciones 8086 (escape de gas) (OpenFING 2020)

- **Tema:** T08 — Entrada/salida, interrupciones y DMA
- **Tipo:** Clase práctica (2020) | **Año:** 2020 | **Duración:** `00:52:23` | **Fragmentos:** 11 | **Palabras:** 4992
- **VTT original:** `OpenFING/Practico_2020/vtt_originales/2020_practico_10_ej03.vtt` | **JSONL RAG:** `OpenFING/Practico_2020/2020_practico_10_ej03_fragmentos.jsonl`

> **Ejercicio:** numeración de la letra 2023 (Práctico 10, ejercicio 3). En el video el docente lo anuncia como "Práctico 10, ejercicio 3" (numeración del curso 2020). Ver [`README_ejercicios.md`](README_ejercicios.md).


> **Nota para agentes de IA:** Transcripción automática depurada en párrafos sin invención ni corrección académica del texto hablado. Contrastar términos técnicos contra `02_Apuntes_Teoricos/` y citar `id` + marca temporal.

## Índice de bloques (5 min)

| Bloque | Rango | Palabras | Inicio texto |
|---:|---|---:|---|
| `p001` | `00:00:00 – 00:05:00` | 517 | Buenos días, hoy vamos a ver el ejercicio 3 del práctico 10, que a su vez e... |
| `p002` | `00:05:02 – 00:10:04` | 603 | Pasan 300 ticks, o sea 30 segundos. En ese caso cierro la válvula y me paso... |
| `p003` | `00:10:05 – 00:15:06` | 561 | Para cerrar la válvula, lo que tengo que hacer es, en la variable ACK, pone... |
| `p004` | `00:15:08 – 00:20:08` | 473 | D, d, dw. Y bueno, así funciona. Así que compilamos el PROC main. Main, PRO... |
| `p005` | `00:20:09 – 00:25:11` | 361 | AND AL,1. Eso se queda con el bit menos significativo de lo que acabo de le... |
| `p006` | `00:25:13 – 00:30:14` | 417 | Así que cmp a h, h. cero comparo a h con cero y si es distinto de cero no t... |
| `p007` | `00:30:15 – 00:35:15` | 448 | Entonces, pregunto por escape. Si es igual a cero. Perdón, si es... Si sigu... |
| `p008` | `00:35:18 – 00:40:17` | 594 | la parte que lee el sensor. O sea que acá tendría que haber puesto una etiq... |
| `p009` | `00:40:18 – 00:45:19` | 417 | Y en la ubicación tics, que es donde tengo reservada la memoria para mi var... |
| `p010` | `00:45:19 – 00:50:23` | 393 | Guardar en el vector de interrupciones, en la posición 9 en este caso, porq... |
| `p011` | `00:50:23 – 00:52:23` | 208 | calcula como un segmento por 16 más el desplazamiento. Entonces ustedes ya ... |

---
## 00:00:00 – 00:05:00

Buenos días, hoy vamos a ver el ejercicio 3 del práctico 10, que a su vez está basado en el ejercicio 7 del práctico 4. Les voy a leer la letra y ahí lo resolvemos. Dice así, se desea modelar el escape de gas en una fábrica de recarga de garrafas. Por este motivo se instala un sistema de seguridad controlado por un procesador 8086 utilizado en forma dedicada. El sistema está formado por un sensor de gas, un extractor y una válvula de corte. El sensor controla la concentración de gas en el ambiente. Es posible conocer si la concentración de gas es peligrosa o no consultando en el registro de entrada-salida del sensor.

El extractor y la válvula pueden controlarse manipulando el registro de lectura-escritura asociado a ellos. La válvula, una vez cerrada, sólo podrá abrirse manualmente. El sistema debe encender el extractor toda vez que este detecte escape de gas, o sea que la concentración de gas es peligrosa, y apagarlo cuando dicho escape culmina. Si el escape persiste por más de 30 segundos, se debe cerrar la válvula y apagar el extractor cuando el escape haya finalizado. Se dispone de un reloj externo que genera una interrupción cada 100 milisegundos, la cual es atendida por la rutina TIEMPO. Bien, y luego tenemos la información de los puertos de entrada-salida, que son los siguientes.

Para el sensor, está en la dirección de entrada-salida-sensor y es un byte para los cuales del bit 7 al 1 están reservados y el bit 0 indica con un 0 si no hay concentración peligrosa y con un 1 si hay concentración peligrosa. y luego para manejar el extractor y la válvula se tiene otro puerto de entrada y salida en la dirección accesorio que también es de un byte y donde el bit cero controla el extractor Y el bit 1, la válvula.

Y del bit 2 al 7 están reservados. Bien. La letra es básicamente la misma del práctico 4. Ustedes ya vieron una solución al mismo. Yo simplemente voy a comentar una solución posible y vamos a ver de qué efectivamente funciona, que es la que vamos a compilar en 8086. Entonces en esta solución, que yo ya la escribí, tenemos un estado normal, un estado de escape. En el estado normal el extractor está apagado. Y me voy a quedar acá mientras la concentración del sensor me diga que no hay peligro. Cuando la concentración está peligrosa, o sea, hay un escape de gas, ahí pongo una variable global que va a llevar en cuenta el tiempo, en tics.

La pongo en cero y me paso a un estado escape. Estando en el estado escape... Si la concentración baja nuevamente de ser peligrosa, o sea no hay escape, me vuelvo al estado normal. Así que puedo estar pasando de acá para acá, cuando hay escape pongo TICS en cero, prendo el extractor y me quedo acá con el extractor prendido. Si deja haber escape me voy al estado normal y apago el extractor. Dejo el extractor apagado. Ahora, si estando en el estado de escape

## 00:05:02 – 00:10:04

Pasan 300 ticks, o sea 30 segundos. En ese caso cierro la válvula y me paso a un estado de emergencia. En el estado de emergencia simplemente si hay escape, mientras siga habiendo escape dejo el extractor prendido y si deja de haber escape apago el extractor. Y de este estado no me voy porque la letra me dice por ahí que una vez que cerré la válvula hay que abrirla manualmente y bueno ahí habría que resetear el sistema. Bien, bueno así que este es el modelo que ustedes ya lo habían visto en un modelo similar en el práctico 4 y ahora rápidamente vamos a ver si esta solución cumple este modelo. Entonces para eso me defino una variable global llamada tx que va a manejar el tiempo.

Y tengo acá la definición de cuántos son 30 segundos, que son 300 ticks. Y tres estados, que son los estados que estoy trabajando. Normal, escape y emergencia. Así que inicializo una variable de estado diciendo que es normal. Luego un comentario que dice que se instalan las rutinas de atención a las interrupciones. En este caso es la rutina tiempo. Se habilitan las interrupciones. Esta era una máquina dedicada, así que arrancaba con las interrupciones deshabilitadas. Bueno, instalo las interrupciones, las habilito.

y hago un while true en el cual en este bucle lo que hago es fíjense que en todos los estados yo necesito saber si hay escape o no chequear en el sensor a ver si hay concentración o no por lo tanto lo hago acá fuera de cualquiera de los estados porque lo voy a precisar para todos y bueno hago char escape igual in sensor Ampersand 1, o sea le aplico una máscara con 1 de tal manera de que la variable escape quede con todos ceros y el bit menos significativo del sensor que es el que me dice si hay o no hay concentración. Luego leo el puerto accesorio y lo coloco en una variable ACC aplicándole la máscara 0xFE.

La máscara 0xFE básicamente es decir, déjame todos los bits del 1 al 7 como están y el bit 0 déjalo apagado. Porque este número en binario es 1111110. Así que al aplicar la máscara entre lo que entra del puerto accesorio y la constante hexadecimal FE, lo que estoy dejando es la palabra que leí con el bit menos significativo en cero. ¿Por qué quiero hacer esto? Porque tengo que calcular después si voy a prender o apagar el extractor. Mirando estos estados vemos que Siempre que hay escape tengo que prender el extractor y cuando no hay escape tengo que apagar el extractor. Así que eso lo hace esta línea que dice ACK hora igual escape.

O sea, la variable ACK queda con lo que había leído del puerto hasta acá más ACK. el bit menos significativo de lo que leí en sensor, o sea el escape. Cuando hay escape tengo que prender el extractor y cuando no hay escape lo tengo que apagar. Luego si entro en lo que sería la implementación de la maquinita de estados, hago un switch estado, si estoy en el estado normal, en ese caso Si hay escape, tengo que cambiarme al estado escape y poner tics en cero, que es lo que hago acá.

Y luego salgo, break. Si estuviese en el estado escape, si no hay escape, tengo que volver al estado normal. Y si pasaron los 30 tics, Los 30 segundos, o sea, si tix es mayor o igual a 300. En ese caso, paso al estado de emergencia y tengo que cerrar la válvula.

## 00:10:05 – 00:15:06

Para cerrar la válvula, lo que tengo que hacer es, en la variable ACK, poner un 0 en el bit 1. tengo que poner un 0 acá. Para eso le puedo aplicar la máscara con hexadecimal fd que es 0xfd en binario es 11111101. Con lo cual apaga el bit que había en la posición 1. Bueno, salgo de este switch y en cualquier caso hago un out al puerto de entrada, salida y accesorio con el valor de accesorio nuevo calculado. El valor nuevo lo que tiene son de los bits 2 al 7, que los deja con el valor que tenían, que habían sido leídos del puerto accesorio. El bit 0 queda con... El bit 0 del sensor, o sea, con 0 apaga el extractor y con 1 prende el extractor.

Y en el bit 1 queda como estaba si no estoy en esta transición y si estoy en esta transición le pone un 0 que es para cerrar la válvula. Bien, y ahí terminaría mi programa main. Noten que en el switch estado este no puse un caso para emergencia porque de acá no salgo. No hay transiciones para salir a ningún lado. Siempre me quedo acá. Y lo único que hago es apagar o prender el extractor de acuerdo a el valor del sensor. Y eso se hace con estas dos líneas. Con estas tres líneas, perdón. Y este out.

Bien. Bueno, y lo último que me queda es la interrupción del tiempo, que en este ejercicio lo único que preciso hacer es tics++. Así que esta sería la parte A del problema. Ahora vamos a compilarlo en 80 o 86. Bueno, ahora vamos a hacer la parte B del ejercicio que nos pide compilar el programa que escribimos en la parte A en 8086. En este caso tengan siempre la cartilla a mano cuando van a compilar. Tengan en cuenta que para los problemas de interrupciones, eso lo vamos a ver cuando implemente la interrupción del tiempo. Para los problemas de interrupciones vamos a suponer que cuando este programa se va a poner en memoria para ejecutar, El segmento de datos y el segmento de código van a ser el mismo.

O sea, van a tener el mismo valor. Eso van a ver asociado a lo que es el mapa de modelo de 8086, en el cual algunos de los segmentos están apuntando a la misma región de la memoria. Bueno, así que pasamos a compilar. Lo primero que tengo que hacer es colocar esta variable que va en memoria, tix, ensamblarla, digamos. Así que la definimos en Assembler poniendo tix. dw porque es una palabra y le podemos poner 0 como valor inicial.

Las constantes que estaban definidas en alto nivel como defines ahora son eqs para ensamblarlas pero básicamente es lo mismo en vez de poner define algo valor es etiqueta eq y el valor. Y por acá definí la constante sensor y accesorio, que son los puertos donde se accedería al sensor y al accesorio. Bien. Así que... Vamos a tener una variable tics que está en memoria. Le reservo espacio con la directiva dw.

Así que la etiqueta tics tiene una palabra reservada inicialmente con el valor cero. Recuerden que si quería definir un byte hubiera usado db, por ejemplo. En este caso quiero una palabra. Así que hiciera una doble palabra.

## 00:15:08 – 00:20:08

D, d, dw. Y bueno, así funciona. Así que compilamos el PROC main. Main, PROC. Tenemos que ver las variables locales a la rutina donde las voy a colocar. Como tengo en principio suficientes registros libres, puedo usar alguno de ellos para... Para mantener las variables, por ejemplo, CL lo puedo usar, que es de 8 bits, lo puedo usar para mantener el estado. Así que podría poner XOR CL, CL.

Vamos a ponerlo en medio con un sordado que usé las etiquetas MOV por si alguien cambiara los valores. Así que haría MOV CL, E normal. Y voy poniendo acá cuáles son las variables que vengo usando. Qué mapeo de variable a registro estoy haciendo. Así que en CL voy a mantener el estado. Ahora tengo que leer, guardar en escape el sensor.

Voy a usar AH para la variable escape y AL para la variable ACK. Bien. Ahora para leer el puerto hay dos variantes si ustedes miran la cartilla en IN van a ver que hay dos variantes de la instrucción IN una que recibe un inmediato que es el número de puerto como segundo parámetro Y otra que recibe dx como segundo parámetro.

O sea, cuando yo voy a leer de un puerto, tengo estas variantes. IN puede ser AL o AX. Y luego puede ser un inmediato o DX. Ahora... Y lo que hace es leer en el puerto apuntado por el segundo parámetro y cargarlo en AL o en AX. Se usa AL cuando estoy leyendo un puerto de 8 bits. Se usa AX cuando estoy leyendo un puerto de 16 bits. En este ejercicio los puertos eran de 8 bits. Y le puedo pasar directamente un inmediato con el número de puerto si es menor a 256.

si el puerto es menor a 256. Ahora, si el puerto puede ser mayor, recuerden que el espacio de direccionamiento de entrada a salida de 886 es de 16 bits, o sea tengo 65.536 puertos distintos. Si el dispositivo atiende, escucha, en algún puerto mayor a 255, entonces tengo que usar sí o sí dx, para indicar el número de puerto. En este ejercicio yo no sé cuál es el puerto asociado a ascensor y tampoco sé cuál es el puerto asociado a accesorio, así que voy a usar la variante in al, dx. ¿Bien? Y para usar esa variante entonces lo primero que tengo que hacer es cargar en dx la constante del puerto que quiero leer.

En este caso estoy compilando int sensor. Así que movdx, sensor. Y luego tengo que usar int al, dx. esta variante de la instrucción para leer el puerto y colocar el resultado de 8 bits en AL. Bien. Pero yo dije que esto está leyendo sensor, lo quiero cargar una variable escape, pero aplicándole la máscara 1. Así que puedo hacer

## 00:20:09 – 00:25:11

AND AL,1. Eso se queda con el bit menos significativo de lo que acabo de leer. Y lo tengo que copiar en AH, que es donde dije que voy a almacenar la variable escape. Así que MOV AH, AL. Y ahí terminé de compilar. char escape es igual a int sensor ampersand 1 bien ahora voy a pasar a compilar la segunda línea que dice char acc igual inaccesorio ampersand 0xfe así que nuevamente tengo que cargar en dx la constante asociada al puerto de accesorio leer el puerto Detalle, yo acá... Entre estado normal, acá está comentado instalar interrupciones y habilitar interrupciones.

Eso todavía no lo hice porque está comentado acá, pero lo vamos a dejar el espacio para ponerlo. Así que main, proc... Esto lo dejo como comentario. Acá va a ir instalar ISDR. Habilitar las interrupciones es una instrucción de Assembler que es STI. Así que ya la pongo. Porque luego la parte C del problema va a ser compilar esta parte, la que está comentada.

Instalar las rutinas de atención a interrupción. Así que ahora leo en el puerto de accesorio. Y le tengo que aplicar una máscara con FE. Así que hago AND. AL, 0XFE. Y ahora me dice que la siguiente instrucción, esta ya es, char ac, es igual a in, accesorio, Hasta ahí compilé esto. Esto se compila directo, es un OR. OR AL, AH.

Ahí actualizo el extractor. Y ahora tengo que compilar el switch estado, que tiene algunos case. Esto se compila como si fuese una secuencia de if then else. Así que tengo que comparar la variable estado con cada uno de los estados por los cuales quisiera estar, pasar. Así que hago cmp, el estado lo teníamos en cl. Lo comparamos con el primer case, con el valor del primer case que es enormal. Y si no es igual salto a la comparación con el siguiente caso. Así que jump not equal a escape.

Y si sí eran iguales es porque entré adentro de este caso. Y en ese momento si llego a entrar lo que tengo que compilar es if escape. Y eso es comparar el valor de h.

## 00:25:13 – 00:30:14

Así que cmp a h, h. cero comparo a h con cero y si es distinto de cero no tengo que hacer nada porque se saltea el if que va al break Así que puedo suponer que al final de este switch voy a poner una etiqueta por acá, que lo que hace es que cada vez que encuentre un break salto por acá. Así que le puedo decir jam not equal a una etiqueta que va a existir más adelante que se va a llamar finSwitch.

Y ahí lo que compile es if escape. Si entró, o sea que si era igual... Perdón, acá es je. Si es igual a cero... Pongo la condición opuesta, si es igual salto. Si es distinto de cero es porque tengo que continuar. En ese caso tengo que poner estado en escape. Estado lo tenía en el registro CL, así que eso es un MOV CL, escape.

Y tengo que poner la variable tix en cero. Y la variable tix está en memoria. Así que voy a hacer un mod world ptr en la dirección tix con el valor cero. Y le digo que es workptr porque lo que hay en esta etiqueta era que quiero mantener una variable de 16 bits, un short de tics de 16 bits. Bueno, hago todo eso y llega de vuelta al break, así que hace un jump a fin switch. Y el programa sigue por acá.

Así que lo siguiente que tengo que compilar es el chequeo de si estoy en el estado escape. Y eso venía de acá. Si no estaba en el estado normal, saltaba una etiqueta escape que es la que va a chequear si estoy en el estado escape. En ese caso tengo que hacer un CMP estado que está en CL con E escape. Si no estoy en ese estado Tendría que ir a la etiqueta default de este switch, pero no tengo una etiqueta default. Por lo tanto, directamente me voy del switch.

Así que si no estoy en escape, me voy a fin switch. Porque no tengo más casos. Si no, tengo que preguntar por la variable escape. Que eso... Esta va en ah, la variable escape, cmp. Y si no está en escape, el estado es normal. Y si sigue habiendo escape, tengo que saltar a una etiqueta que va a ser el segundo if, o sea, una etiqueta else. O sea que si son iguales, Voy a una etiqueta, le voy a llamar else.

## 00:30:15 – 00:35:15

Entonces, pregunto por escape. Si es igual a cero. Perdón, si es... Si sigue habiendo escape, así que si no es igual a cero, ahí tengo que preguntar por el siguiente if, que es el else. Si sí era igual a cero, en ese caso, estado es igual a normal. Así que ahí hago mob cl,e normal. Y en ese caso sale de este if then else y llega hasta el break, por lo tanto hace un jump fin switch.

Si no, sigo compilando la etiqueta del else y en este caso lo que tengo que hacer es comparar la variable tics con los 30 segundos, que era esta etiqueta, esta eq. Así que esto lo puedo compilar directamente haciendo una comparación. de la variable que está en memoria, tx, con la constante t30seg. entonces si es mayor tengo que hacer todo esto y si es mayor o igual tengo que hacer todo esto y si es menor sale de este if llega al break y se va al fin del switch otra vez así que hago un jb si es menor a fin switch y si no es porque es mayor y en ese caso lo que tengo que hacer es Aplicarle la máscara con 0xfd a la variable acc.

Y la variable acc la mantengo en al. Así que eso lo pondría con and al, 0xfd. Esto es para que la variable ahora ponga en 0 el bit que iba a cerrar la válvula. Y me paso al estado de emergencia. Mob. CL, E, emergencia. Bien. Bueno, y acá tengo un break que hoy lo estuve compilando todo a un jump a FinSwitch, pero este es el último break y de ahí ya voy a seguir ejecutando el código.

Así que simplemente pongo FinSwitch Esta es la etiqueta y tengo que compilar el out accesorio, acc. En dx de hecho ya tengo la constante accesorio, porque no modifique DX, DH ni DL en este código, así que en DX ya tengo accesorio, pero si ustedes están ensamblando ahí no tienen por qué darse cuenta de ese detalle, así que lo pueden volver a poner. Lo vuelvo a poner. DX como accesorio. Pero ya estaba, DX ya tenía este valor. Y ahora hago OUT.

dx, al. Out es igual a in en el sentido de las combinaciones de parámetros que reciben. Puede ser dx o un inmediato de 8 bits y lo que se hace out puede ser al o ax dependiendo si estoy escribiendo un puerto de 8 bits o un puerto de 16 bits. Y ahora tengo que compilar este fin de bucle que tendría que ser una etiqueta while que a dónde va a

## 00:35:18 – 00:40:17

la parte que lee el sensor. O sea que acá tendría que haber puesto una etiqueta while y acá hago un salto a while. Y ahí terminé de compilar mi programa principal. Así que esto sería mainnp. Y ahora tendría que compilar la rutina que atiende la interrupción del tiempo. Y eso es tiempo. Es un procpar, pero en realidad no lo voy a llamar directamente, sino que se va a llamar cuando ocurra una interrupción. No lo voy a llamar yo directamente.

Y lo que tengo que hacer en cualquier rutina que tiene interrupciones es preservar el contexto que voy a modificar. Hacer lo que tenga que hacer rápido. recuperar el contexto y retornar de la interrupción. En este caso, en realidad, no tengo más contexto para preservar porque lo único que tengo que hacer es modificar la variable tics. Y acá va lo que les comentaba al principio de que cuando veamos problemas de interrupciones vamos a suponer que el segmento de códigos y el segmento de datos apuntan a la misma región de la memoria. En este problema particular, como era una máquina dedicada y solo yo estoy modificando el código y supongo que no hay nada externo que modifique ningún registro, igual funcionaría todo.

Pero, en general... Si no pueden pasar cosas, puede llegar a funcionar mal mi rutina si no tengo en cuenta estas cosas. Yo tengo mi mapa de memoria. Por acá están las direcciones altas y por acá las direcciones bajas. Y normalmente tengo mi segmento de códigos que apunta a cierta región. Mi segmento extra que apunta a alguna otra región. El de stack. Puede estar solapado por acá, por ejemplo. Bueno, el de ese puede estar también por acá, por ejemplo.

Solapado. Eso, en principio, puede ser una cosa así. Y en los ejercicios de interrupciones, el problema es el siguiente. Que cuando ocurre una interrupción, ¿cuál es lo único que yo sé a ciencia cierta cuando empiezo a ejecutar esta interrupción? Solamente sé el valor del registro CS. El registro de código. Es el único registro que sé cuál es su valor. Bueno, y el IP, pero el IP no tengo acceso a él. Acceso directo. Entonces, si yo quiero acceder a una variable memoria, lo que yo quisiera es que tanto el segmento de datos como el segmento de códigos estén mapeados directamente.

a la misma región de la memoria, de tal manera que yo pueda acceder a una variable prefijando el segmento de código, que es el único que sé su valor. Porque supónganse, no es el caso de este ejercicio, que por algún lado del programa yo cambio el valor del registro de S para un valor mío que me interesa usar para alguna cosa. Y luego ocurre una interrupción. Si yo en ese momento quiero acceder a través de DS, si me lo cambiaron de lugar, estoy accediendo a una región de memoria que no era la que quería. Entonces, si yo supongo que tanto CS como DS apuntan a la misma región de la memoria, entonces si alguien me modifica DS y ocurre una interrupción, no importa porque yo puedo igual seguir usando CS que sé que tenía el valor original de DS. Entonces, es por esto que ahora para compilar tics++ lo único que voy a hacer es escribir inc workptr cs://tics O sea...

Voy a modificar la palabra de memoria apuntada por la base, el segmento CS, que estoy suponiendo que era el mismo que el DS cuando se ensambló todo esto y se puso en memoria.

## 00:40:18 – 00:45:19

Y en la ubicación tics, que es donde tengo reservada la memoria para mi variable de tics. Bien. Y esta es la única instrucción que preciso ejecutar en tics. Y lo que tengo que hacer después es retornar de la interrupción. Eso se hace con irret. No se olviden que las interrupciones no retornan con ret, retornan con irret, porque además... de quitar el CS y el IP, desplazamiento y offset de donde estaban cuando ocurrió la interrupción, también retiran las flags. Así que termino con esto y hago tiempo en P. Bien, y con eso termina la parte B de este ejercicio.

Y vamos a ver la parte C. La parte C dice... Si la interrupción del reloj, la del tiempo, es la 9... O sea... La interrupción del temporizador es la 9. Y la rutina de tiempo se ensambla a partir de la dirección de memoria física. 0x3340A Esta es la dirección de memoria absoluta donde se ensambló, se colocó en memoria esta rutina. Escriba el código assembler que instala la interrupción.

Bien. Entonces, primero, esto es lo que iría acá, donde dice instalar interrupción. Es lo que voy a hacer ahora. Primero voy a escribir como uno, si no me dijeran dónde está la dirección exacta donde quiero, donde se coloca la rutina y simplemente quiero hacer un código que cuando lo ensamble ya instale la interrupción, lo que usaría serían las directivas segment y offset del ensamblador que ubican en qué segmento y en qué desplazamiento supone que está la rutina que quiero acceder. Para instalar las interrupciones hay que tener en cuenta dónde está el vector de interrupciones. Instalar una interrupción es simplemente ubicar en el vector de interrupciones la ubicación de la interrupción que quiero instalar y poner ahí el segmento de desplazamiento de donde arranca la rutina que atiende las interrupciones.

Entonces recuerden que el vector de interrupciones si por acá están las direcciones altas y por acá las direcciones bajas de memoria, el vector de interrupciones ocupa las primeras 1024 bytes de la memoria. Los primeros 4 bytes son para la interrupción cero. los segundos 4 bytes para la interrupción 1 y así sucesivamente hasta los del byte 1020, 1021, 1022 y 1023 que ahí está el puntero a la interrupción 255 y a su vez cada uno ocupa 4 bytes Primero, en la parte baja está el desplazamiento.

Y en la parte alta está el segmento. Bien. Entonces lo que tengo que hacer para instalar la interrupción es...

## 00:45:19 – 00:50:23

Guardar en el vector de interrupciones, en la posición 9 en este caso, porque me dicen que la interrupción del tiempo está en la interrupción 9. En la posición 9 de ese vector tengo que guardar el desplazamiento y el segmento de la rutina tiempo. Bien, para acceder... a la región de memoria baja, lo que tengo que hacer es colocar en algún registro de segmento el segmento que mapea la parte baja de la memoria, el segmento cero. Pero no puedo mover una constante a un registro de segmento. Lo tengo que hacer a través de, por ejemplo, un registro de uso general.

Entonces puedo poner mov ax coma cero mov ES coma AX. Ahora ES está apuntando a esta región de la memoria, la parte baja de la memoria. Y como cada elemento ocupa 4 bytes, en realidad si bien IRQ tiempo es la interrupción 9, yo puedo definirme otras constantes IRQ tiempo offset es IRQ tiempo por 4 y IRQ tiempo segmento Es IRQ tiempo por 4 más 2.

Bien. Entonces, lo que yo haría es un MOV. Vuelve de R, S, dos puntos y arreglo tiempo offset con offset tiempo. Acá sería si estuviera usando las directivas que me provee el ensamblador. OC tiempo ya ubica dónde estaría el desplazamiento de la rutina tiempo. De acuerdo al ensamblador. Y... Mod... ES dos puntos IRQ.

Tiempo. Segment... con segment. Esto es lo que haría si yo no me hubieran dicho que lo tengo que poner exactamente en la dirección efectiva 0x3340a. O sea que IRQ tiempo 11 es IRQ tiempo que es 9 por 4, o sea 36. Esto es la dirección 36. El desplazamiento 36 respecto del segmento ES. Y el segmento ES vale 0. Y por eso estoy apuntando por acá.

En la dirección 36 está offset 0. Voy a poner offset de timer. Y acá segment de timer. La 38. Que es IRQ tiempo, que es 9 por 4, 36, más 2, 38. Bien. Pero el ejercicio en particular ya me está diciendo en qué dirección ponerlo así que no voy a usar estas directivas offset tiempo y segment tiempo sino que tengo que ponerlas constantes. Entonces para eso tengo que separar la dirección efectiva que era 0x3340a en un segmento y un desplazamiento.

Y bueno, la manera más fácil, ustedes recuerden que la dirección efectiva se

## 00:50:23 – 00:52:23

calcula como un segmento por 16 más el desplazamiento. Entonces ustedes ya saben que el desplazamiento siempre tiene los 4 bits menos significativos de la dirección efectiva. Ese es el desplazamiento y el segmento siempre tiene que tener si o si los 4 bits más significativos de la dirección efectiva. Y los del medio pueden estar tanto en el desplazamiento como en el segmento, a gusto de cada uno. Pero en realidad en este caso el más sencillo es decir que el segmento puedo poner 0x3340 y el desplazamiento que sea simplemente 0xa. De tal manera que si yo hago segmento por 16, corro los cuatro lugares a la izquierda, y a eso le agrego el desplazamiento, y eso forma la dirección 0X3340A.

Así que acá, como va el desplazamiento, pondría 0XA. y acá como va el segmento pondría 0x3340. Así que este código iría acá. Si la máquina fuese no dedicada, no es este caso, en la instalación de las interrupciones antes habría que deshabilitarla porque no sabría si si estaban habilitadas o no, y si llego a toquetear por acá el vector y voy por la mitad y ocurre una interrupción, podría ser una catástrofe. Así que con esto terminamos el ejercicio 3 del práctico 10.
