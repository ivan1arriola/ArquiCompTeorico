---
id: "T09_2020_practico_11_ej05"
curso: "Arquitectura de Computadoras"
categoria: "por_tema"
tema_codigo: "T09"
tema: "Rendimiento, pipeline, superescalares y jerarquía de memoria"
tipo: "practico_2020"
anio: 2020
numero: 15
titulo: "Práctico 11, ejercicio 5 — Memoria caché"
anuncio_docente_2020: "Práctico 11, ejercicio 5"
duracion: "01:17:58"
fragmentos: 16
subtitulos: 1197
palabras: 9447
fuente_vtt: "OpenFING/Practico_2020/vtt_originales/2020_practico_11_ej05.vtt"
archivo_jsonl: "OpenFING/Practico_2020/2020_practico_11_ej05_fragmentos.jsonl"
---

# Práctico 11, ejercicio 5 — Memoria caché (OpenFING 2020)

- **Tema:** T09 — Rendimiento, pipeline, superescalares y jerarquía de memoria
- **Tipo:** Clase práctica (2020) | **Año:** 2020 | **Duración:** `01:17:58` | **Fragmentos:** 16 | **Palabras:** 9447
- **VTT original:** `OpenFING/Practico_2020/vtt_originales/2020_practico_11_ej05.vtt` | **JSONL RAG:** `OpenFING/Practico_2020/2020_practico_11_ej05_fragmentos.jsonl`

> **Ejercicio:** numeración de la letra 2023 (Práctico 11, ejercicio 5). En el video el docente lo anuncia como "Práctico 11, ejercicio 5" (numeración del curso 2020). Ver [`README_ejercicios.md`](README_ejercicios.md).


> **Nota para agentes de IA:** Transcripción automática depurada en párrafos sin invención ni corrección académica del texto hablado. Contrastar términos técnicos contra `02_Apuntes_Teoricos/` y citar `id` + marca temporal.

## Índice de bloques (5 min)

| Bloque | Rango | Palabras | Inicio texto |
|---:|---|---:|---|
| `p001` | `00:00:01 – 00:05:03` | 639 | Buenas a todos. Bienvenidos al práctico número 11 y último práctico del cur... |
| `p002` | `00:05:07 – 00:10:09` | 729 | la cosa se complica un poquito. Acá va una memoria calle que también por ef... |
| `p003` | `00:10:10 – 00:15:10` | 627 | Si es la 0, la 1, la 2, la 3, etc. Entonces, la parte 1 del ejercicio pide.... |
| `p004` | `00:15:12 – 00:20:14` | 673 | O sea que sabemos que acá hay efectivamente 2 a la 12 igual 4096 líneas. Bi... |
| `p005` | `00:20:15 – 00:25:18` | 666 | Entonces imagínense que... Esto es un dibujo muy informal. Esta es la RAM y... |
| `p006` | `00:25:20 – 00:30:22` | 550 | 0. Luego, en la siguiente dirección de memoria, perdón, en la siguiente... ... |
| `p007` | `00:30:22 – 00:35:24` | 608 | Pero entonces, volviendo a esta parte de acá, ahora vamos a seguir trabajan... |
| `p008` | `00:35:24 – 00:40:23` | 598 | ¿Está bien? Acuérdense que 2 a la 20 es un m. Me gustaría poner algún lado ... |
| `p009` | `00:40:25 – 00:45:26` | 767 | Es decir, lo que estamos buscando no está en la calle. Y en este caso por c... |
| `p010` | `00:45:26 – 00:50:28` | 587 | Esto lo estoy poniendo en decimal. Entonces, a ver si esta historia les sue... |
| `p011` | `00:50:28 – 00:55:30` | 484 | Parte... C. Se propone un cambio en el algoritmo que recorra primero las co... |
| `p012` | `00:55:30 – 01:00:32` | 628 | vacía. Y después lo siguiente es por conflict. Entonces, esto sigue dando n... |
| `p013` | `01:00:36 – 01:05:35` | 552 | las siguientes dos van a ser el conjunto 2 etcétera etcétera etcétera y ent... |
| `p014` | `01:05:37 – 01:10:35` | 482 | Y vamos a anotar acá también entonces 1024 conjuntos. Entonces ahora para i... |
| `p015` | `01:10:40 – 01:15:45` | 620 | Voy a buscar ahora sí el byte número 4 del conjunto 0 con tag 8. Vengo al c... |
| `p016` | `01:15:50 – 01:17:58` | 237 | con 8 enteros, con 8 voy a poner ints propiciando 7 hits posteriores y me q... |

---
## 00:00:01 – 00:05:03

Buenas a todos. Bienvenidos al práctico número 11 y último práctico del curso 2020 de Arquitectura de Computadoras. Este práctico versa de los temas pipeline y jerarquía de memoria. Si bien pipeline está relegado a algunas preguntas teóricas nomás, también es parte del práctico y también para el parcial final. Los ejercicios son de jerarquía de memoria y el que vamos a realizar, el ejercicio 5, es de jerarquía de memoria. Paso a leer la letra y explico unas cositas teóricas en el medio. Ejercicio 5. Sé un computador de 32 bits y memoria direccionable por bytes.

Arriba fui anotando los datos relevantes del problema. que dispone de una memoria caché de 128 kbytes y líneas de 32 kbytes, con una organización de correspondencia directa. Considere el siguiente fragmento del código. Hay un for de 0 a 512 y otro for anidado, que lo que hace es sumar dos matrices, A y B, y colocar el resultado en la matriz T. Donde A, B y C representan matrices cuadradas de 512 por 512 números enteros, ¿Qué se almacena en memoria en forma consecutiva? Eso es muy relevante. Cada matriz, a su vez, se almacena por filas. La matriz A comienza en la dirección 0x001000000.

Ese dato no lo escribí, lo vamos a usar un poco al final, así que cuando llegue a esa parte lo anoto. Entonces dice, especifique cómo se divide la dirección de memoria entre etiqueta, línea y desplazamiento. Justifique. Vamos a arrancar con la parte A, que es esa que mencioné. Parte A. Esta parte del ejercicio ya nos da bastantes datos porque dice, ya nos dice específico cómo se divide la dirección de memoria entre tag, línea y desplazamiento. O tag, línea, byte, que es el nombre que voy a usar yo.

Normalmente en estas partes no les decimos cómo se divide, o sea, cuáles son las secciones de la dirección de memoria. O sea, lo tienen que saber ustedes. En este caso ya se les dice explícitamente que como es correspondencia directa, una dirección de memoria se va a interpretar como tag, línea y byte. Así que vamos a tener una dirección de memoria. Y sabemos que por ser correspondencia directa, ahora voy a explicar un poquito más a qué refiere eso, esto se interpreta. como tres campos. Hay los que llamamos tag o etiqueta.

Línea. Ahí le voy a poner un número de línea para que quede más claro. Y byte. ¿Está bien? Porque vamos a explicar un poco qué es lo que se pretende hacer con esto. Nosotros sabemos que la CPU opera con la memoria RAM. a la cual le pide datos. La memoria RAM por efectos didácticos la voy a dibujar así, vertical, para recordar que la accedemos como un arreglo, desde la dirección cero hasta la dirección, la última, F, F, F, tantos bits como tenga la dirección.

Y entonces, cuando la CPU requiere un dato, cuando la CPU hace un load para usar la sintaxis del obligatorio, o un mob desde memoria para usar la sintaxis de x86, la CPU le pasa una dirección de memoria. En este caso es de 32 bits, ahora explico por qué. Entonces, para la memoria devolver la dirección número... Esa dirección de memoria que tiene esa dirección es bien fácil. Es indizar el arreglo de memoria en esa dirección. O sea, devolver el byte, en este caso, porque es direccionamiento de byte. El byte que está ubicado en la dirección de memoria que tiene esa dirección. O sea, si yo pido la dirección, vamos a usar la que estaba en el ejercicio 0x001.

0x001. La memoria RAM lo que tiene que hacer es ir hasta esa dirección, fijarse en el arreglo posición número 0x001000 y devolver ese byte. Eso es bien fácil de hacer. Ahora, cuando aparece una calle en el medio,

## 00:05:07 – 00:10:09

la cosa se complica un poquito. Acá va una memoria calle que también por efectos didácticos la voy a dibujar más bien cuadrada. Esto era la RAM. Y acá voy a poner la calle. Porque ¿cuál es lo que pasa? La calle no se organiza de la manera que se organiza la van. No lo concebimos como un arreglo donde cada dirección de memoria tiene su posición. La calle para empezar es mucho más chica. ¿Por qué es mucho más chica? Bueno, porque es una memoria mucho más rápida.

Es parte de la idea de la jerarquía de memorias que a medida que nos alejamos de la CPU, aumenta el costo, perdón, disminuye el costo. Costo por bit. Disminuye la velocidad de acceso. Ese es más o menos el tradeoff. Es más barato, pero más lento a medida que nos alejamos del CPU. Entonces la Gagea es una memoria que es más rápida. por estar más cerca, pero también es más cara. Entonces, como es más cara, no se suelen poner de gran tamaño, porque ese es el compromiso que se hace.

Entonces, estaba explicando que la calle... Es más chica y se organiza distinto. Entonces necesitamos saber cómo ubicar una cierta palabra que se está buscando, un cierto byte que se está buscando en memoria dentro de la calle para ver si eso que estamos buscando está en la calle o no. Ya aprovecho a repasar un concepto teórico. La calle lo que hace es, para respetar los principios de jerarquía, los principios de localidad espacial y temporal, cuando la CPU pide algo a la RAM, si no está en calle, la memoria de calle guarda porciones de la memoria RAM en la calle, en lo que llamamos bloques, que suelen ser de tamaño más grande.

que es una palabra de memoria. En este caso son de 32 bytes. Y lo guarda dentro de una línea de caché. Entonces, necesitamos un esquema, una interpretación de la dirección de memoria que nos permita saber si una dirección está o no guardada en la caché. Y ahí es donde aparecen las funciones de correspondencia. En este caso es una función de correspondencia directa. Voy a agrandar un poquitito la caché. Esto va a ser de vuelta a la calle, ¿no? Y vamos a concebirla. Esto está en el teórico, está un poquito distinto el dibujo.

A mí me queda más claro así. Imagínenselo como un cuadradito que está organizado por filas. Cada fila tiene seguro... unos bits a la izquierda que es lo que llamamos el tag y por lo menos unos cuantos bytes para lo que es la línea. Está bien? Entonces cuando se quiere guardar algo en caché se va a buscar a memoria el bloque correspondiente, se ubica en la línea y se coloca el número de tag que identifica esa línea dentro de la memoria. Entonces para el caso de correspondencia directa ¿Qué significa esto?

Una dirección de memoria para ubicarla. Bueno, primero que nada tenemos que saber cuántos bits corresponden al tag, cuántos bits corresponden al número de línea y cuántos bits corresponden al byte. Eso lo vamos a sacar de todo el problema. Pero lo importante es que primero tomo el número de línea y esto me va a decir en cuál de las líneas de la calle busco el dato que estoy buscando. Cuando llego a esa línea, por ejemplo, imagínense que acá hubiera 0010, o sea el número 2. Yo vendría a esta línea de acá. Esta es la 0, esta es la 1, esta es la 2.

Y compararía el tag del inicio de la dirección con el tag que está guardado acá. en esta línea de la calle. Si coinciden, es que lo que yo estoy buscando, lo que la CPU quiere en este momento, que es el byte de esta dirección, está en esta línea, está efectivamente en la calle. Eso es lo que se llama un hit. Y entonces sé que esta línea, que recuerden en este caso es de 32 bytes, los tamaños a veces se pueden confundir un poco, porque lo dibujé medio chiquito, pero acá debería ser 32 bytes para este ejercicio. Con los bits menos significativos de la dirección, lo que voy a hacer es indizar dentro de este pequeño arreglo de 32 bytes para saber cuál de las palabras acá efectivamente estoy buscando.

## 00:10:10 – 00:15:10

Si es la 0, la 1, la 2, la 3, etc. Entonces, la parte 1 del ejercicio pide... sabiendo que la dirección de memoria se interpreta de esta manera para buscar en todo el caché, porque es correspondencia directa, indicar cuáles son los tamaños de estas secciones. Entonces, acá es donde entran los datos del problema. Hay varios razonamientos para hacer. El más fácil de todos es cuando nos dicen el tamaño de la línea, cuando nos dicen que esta línea tiene 32 bytes, esto está dado por letra, sabemos que el campo byte de la dirección va a ocupar 5 bits.

Esto no se debe ver desde ahí. 5 bits. ¿Por qué 5? Porque una vez que yo encontré la línea en la cual está la dirección que yo quiero, o sea, la línea con la cual está el dato que yo estoy buscando, tengo que tener por lo menos 5 bits para poder identificar cada uno de los posibles bytes que hay acá. Recuerden que acá hay 32. Acá hay 32 bytes, del 0 al 31. Para yo poder decirle a la calle, no, quiero efectivamente este byte, preciso 5 bits para indizar dentro de la línea. ¿Está bien?

O sea, siempre va a ser logaritmo en base 2 del tamaño de la línea. Eso es lo primero que se puede deducir. Es de las primeras deducciones que se hacen en este tipo de ejercicios porque normalmente les damos el tamaño de la línea. A su vez, también decimos cuál es la capacidad de la calle de 128 KB. Eso no incluye la parte del tag. Eso es cuánto puede guardar en la zona de las líneas. Y eso normalmente lo pueden pensar... Yo lo suelo pensar así en realidad. Como un área.

Piensen que la capacidad de la calle es el área. Es 128 kbytes en este caso. Y sabemos que el ancho es 32 bytes. Porque es cuántos bytes tiene cada línea. Eso nos permite fácilmente sacar cuántas líneas hay en la calle. Porque es 128k bytes sobre 32 bytes. ¿Está bien? Esto es un jueguito que pasa en casi todos los ejercicios. Tenemos que, dada la calle que tiene una capacidad, una altura, entre comillas, para decir la cantidad de líneas, y una anchura, entre comillas, para hablar de cuánto ocupa cada línea, siempre les damos dos de esos tres datos.

Les damos o la cantidad de líneas y el ancho, y tienen que decir la capacidad para algo, O les damos la capacidad y el número de líneas. O les damos la capacidad y el ancho de la línea. ¿Está bien? Entonces en este caso hay que sacar esto haciendo una cuentita. Que es bien fácil la cuenta. Vamos a... Lo voy a escribir. También lo voy a poner acá. Esto, en general, estos ejercicios se hacen como una serie de razonamientos. Habría que haber escrito, como la línea es de 32 bytes, entonces la sección byte ocupa 5 bits.

Y ahora vamos a poner, como la calle ocupa 128k bytes y la línea... Ocupa también, bueno, podría poner otra palabra, pero ocupa 32 bytes. Entonces, número de líneas es igual a 128k bytes sobre 32 bytes. Se nos van los bytes. Y ahora intento pensar en potencias de 2, es la manera más fácil de resolver esto. Porque expresarlo todo como potencias de 2 facilita bastante las cuentitas. 128 es 2 a la 7. Del 2 a la 1, del 2 a la 10, se lo tienen que saber más o menos de memoria.

K es 2 a la 10. La letra K es una manera de resumir 2 a la 10. Sobre 2 a la 5, que es 32. Entonces el número de líneas es 2 a la 12.

## 00:15:12 – 00:20:14

O sea que sabemos que acá hay efectivamente 2 a la 12 igual 4096 líneas. Bien. Bien. ¿Y ese dato por qué es relevante? Porque nos permite sacar esta parte de acá. Si yo necesito que este campo me diga en qué línea está ubicado el dato que yo quiero, entonces tengo que tener por lo menos una cantidad de bits que me permita indizar todas las líneas. En este caso es bien fácil porque como yo sé que es 2 a la 12, si acabo de precisar, de vuelta con el logaritmo en base 2, 12 bits...

para indicar la línea. ¿Me siguen ahí? Con 12 bits yo puedo generar 2 a la 12 4096 combinaciones y puedo indizar cada una de las líneas de acá. Y lo último es el tag. que para poder saber cuántos bits ocupa, tendrían que saber el largo de la dirección y restar nomás. En este caso nos dicen que la CPU es de 32 bits. Esto era una pregunta en la sección de arquitectura, en el práctico de arquitectura con Newman, hay una pregunta teórica que dice, ¿qué se puede saber de la CPU cuando te dicen que es de n bits? En este caso 32.

Y la respuesta era, bueno, típicamente es el bus de datos, el ancho del bus de datos, el ancho de los registros, el ancho del camino de datos de la CPU, que normalmente es el ancho de la palabra con la que trabaja la ALU. Pero en ningún lado de esa respuesta está la dirección de memoria. De todos modos, en este práctico, hacemos una extensión un poco laxa de esto y normalmente pueden asumir que si les decimos que la CPU es de 32 bits, bueno, talas direcciones, asuman que también son de 32 bits. por más que no sea técnicamente correcto no es algo que se cumpla siempre en las arquitecturas normalmente las arquitecturas si son de 32 bits igual pueden tener palabras de hasta 40 para direccionar un tera o más o mismo CPUs de 64 bits normalmente no tienen unos buses de direcciones tan grandes porque 64 bits podes direccionar 16 exabytes y eso no hay por ahora no tenemos esa cantidad de memoria RAM Ni de memoria virtual.

Entonces, decía que esto va del 0 al 31. ¿Está bien? Porque tenemos 32 bits. O sea que el campo byte va del bit 0 al 4. El campo línea va del 5 al 17. No, del 5 al 16, perdón. Y el tag va del 17 al 31, que me deja los 17 bits más arriba. Si le hice mal las cuentas. 32, 20, no. 15.

Había hecho mal las cuentas. 15 más 5, 20, más 12, 32. Bien, esto es la parte A del problema. Porque normalmente estos ejercicios empiezan siempre así. Le decimos, bueno, dígame cómo se interpreta esta dirección y después vamos a trabajar sobre esto. Entonces, repitiendo un poco, cuando la CPU pide una dirección a la memoria caché, la memoria caché lo primero que tiene que hacer es determinar si esa dirección, si el dato contenido en esa dirección está guardado o no en la caché. Y ese algoritmo se hace de esta manera, como explicaba antes. En el caso de correspondencia directa, se busca el número de línea en la caché.

O sea, básicamente se indiza esto como si fuera un arreglo. Me comparo, imagínense que vengo a esta línea, comparo lo que hay en el tag contra el tag de la dirección. Si está, si son iguales, es que lo que estoy buscando efectivamente está en la calle y puedo usar los bits de byte para indizar en este pequeño segundo arreglo y obtener el byte correspondiente. Si no está, significa que lo que está acá o bien es nada en el caso de una calle vacía. O es otro bloque de memoria que también se ubicaría dentro de la misma línea. ¿Eso por qué pasa? De vuelta, porque la calle es más chiquita que la memoria RAM.

## 00:20:15 – 00:25:18

Entonces imagínense que... Esto es un dibujo muy informal. Esta es la RAM y la calle entra varias veces. Imagínense como que la calle entra una vez acá, otra vez, otra vez, otra vez. Entonces si pegaran la calle una vez arriba de la otra de la RAM... habría varias direcciones que caerían en la misma línea de la calle. Si esto les pareció raro, ignórenlo. Puede ser un truquito visual para algunos. No es fundamental que hayan entendido eso que dije. Bueno. Parte B.

A ver si no tenía nada más para comentar de esto. No. Parte B. Calcule la tasa de aciertos que se produce en la memoria caché para el fragmento del código anterior, suponiendo que la caché está inicialmente vacía. O sea, te preguntan. Se ejecuta esta cosa de acá. ¿Cuántas veces, de las veces que se accede a la memoria, ocurre hit y cuántas ocurre miss? Recuerden que hit era cuando yo voy a buscar algo y efectivamente está en la caché. Y miss es cuando voy a buscar algo y no está en la caché.

y bueno de ahí se puede sacar lo que es el hit rate vamos a la parte B esto si creo que me va a entrar acá vamos a poner primero hit rate o tasa de aciertos es el número de aciertos sobre el número de accesos totales O sea, esto claramente es un número entre 0 y 1, porque todos los hits, si hay un hit es porque hubo un acceso. Y después hay, en realidad, es número de accesos igual número de hits más número de misses. Esto es claramente una tasa, va entre 0 y 1. Bueno, entonces, para hacer esto, ¿qué hay que hacer? Cuando se ejecute todo esto, cuando se ejecute este algoritmo, van a haber muchos accesos a memoria.

O sea, en particular cada vez que se ejecuta esta sentencia, tenemos en este orden, primero un acceso a subij, para leerlo, después un acceso a b subij, también para leerlo, y después un acceso a c subij para escribirlo, con la suma. O sea que son 512 por 512 por 3 la cantidad de accesos, Y eso es un número enorme, lo cual rápidamente les tiene que dar la idea de que no vamos a calcular este número exacto, o por lo menos no vamos a calcular este número contando. Vamos a calcular ese número haciendo algunos razonamientos. Pero la manera normal de empezar esto es ver los primeros accesos y tratar de sacar alguna conclusión. Vamos a empezar con el primero.

A ver, vamos a ver el primer acceso. Lo primero que pasa es que iba al estero. j vale 0, se ejecuta esta sentencia, y después se va a ejecutar esto que yo les decía, cuando se compila este tipo de sentencias, primero se realiza la búsqueda del primer operando, después la búsqueda del segundo operando, así de izquierda a derecha, y después se hace el add, y al final se va a hacer el save en memoria. Imaginen cómo compilarían esto en 8086. Entonces lo primero que se va a acceder es la dirección A sub 0, 0.

Y para poder interpretar cualquier cosa en esto, para poder seguir el análisis, tenemos que ver qué dirección de memoria es eso. Entonces para eso es que viene el dato de la parte de la letra. Que te dice que las matrices se ubican en memoria de forma contigua. Creo que dice que están por filas. Sí. Cada matriz a su vez se almacena por filas y la matriz A comienza en la dirección bla bla bla 0x001 00000. Entonces vamos a hacer un dibujo. Acá de la RAM. Voy a hacerlo lo más prolijo posible que no es mucho porque no soy muy prolijo en general.

Y por acá... Vamos a poner la dirección 0x00100000. Está bien, es una hexadecimal de 8 nibbles, 8 por 4, 32 bits. Y en esta dirección se encuentra A sub 0,

## 00:25:20 – 00:30:22

0. Luego, en la siguiente dirección de memoria, perdón, en la siguiente... flechita que voy a hacer está a sub 0 1 y espero que se vea bien desde ahí no tengo manera de darme cuenta pero hice la flechita al inicio del bloquecito porque en realidad esto ocupa más de un byte el a sub 0 0 es un entero y el A01 también. Son todos enteros los componentes de esta matriz y por lo tanto ocupan más de un byte. ¿Por qué? Acordémonos de representación interna de datos.

Un entero se representa normalmente con más de 8 bits y con cuántos bits depende un poco del lenguaje de programación, un poco de la arquitectura. Lo normal es que para las arquitecturas de 32 o más bits, el int tenga 4 bytes. O sea, vamos a poner acá, arquitectura de 32 bits. Vamos a poner int de 32 bits. También, o sea, 4 bytes. En 8086, que es una arquitectura de 16 bits, Si ustedes ven los ejercicios, van a ver que, esto lo debe haber dicho Gustavo en los prácticos pasados, van a ver que los enteros se compilan a 16. Igual para facilitarles, normalmente ponemos short en esos ejercicios, porque les queda bien claro que son de 16.

Pero en 8086 los ints también se compilan a 16. En este caso, como estamos en una arquitectura 32, esto se compila a 32 bits, o sea, a 4 bytes cada uno. O sea que el siguiente... entero de la matriz va a estar en la dirección 0004 porque 4? porque recuerden que esto es una arquitectura que direcciona de bytes o sea que cada byte de memoria tiene una dirección distinta y por tanto para pasar de un entero al siguiente tengo que atravesar 4 bytes de memoria Y, por tanto, la siguiente dirección con enteros es 0004.

Y la siguiente va a ser 8, y la siguiente C, y la siguiente 1, 0, etc. Acá se va a guardar de la A000 a la... Voy a dejar poco espacio porque tengo que escribir bastante para abajo. Hacia la A0511... Y después del A0511 viene el A150. ¿Esto por qué? Porque dice que la matriz está almacenada por filas. Podría calcular las direcciones acá, pero... ¿Para qué? Después si las precisamos las calculo. Pero con esto quería mostrar que va primero el 0, 0, después el 0, 1, bla, bla, bla, bla, hasta el 0, 511. Y después empieza la segunda fila de la matriz, la 1, 0.

O sea, imagínense así, si la matriz es así. Y este es el 0, 0, este es el 0, 1, 0, 0, 0, 1, 0, 2, bla, bla, bla, bla, 0, 511. después empieza este, o sea se guarda así esta vueltita puede confundir un poco se guarda primero toda esta fila después la segunda fila así hasta que llegamos a las 512 filas o sea que por acá abajo va a estar obviamente estos puntitos suspensivos No se corresponden con tamaños reales ni cerca. Porque acá tenemos el A511, 511. Y inmediatamente después empieza el B00.

Porque dice que las matrices se almacenan de forma contigua. Y eventualmente, si seguimos para abajo, esto va a guardar toda la matriz B. Eventualmente va a arrancar la matriz C00. ¿Está bien?

## 00:30:22 – 00:35:24

Pero entonces, volviendo a esta parte de acá, ahora vamos a seguir trabajando un poco en esta parte. Pero para lo que nos interesaba de esta... que era saber dónde empezaba el A00, ya está. El A00 empieza en la dirección 0x001 00000 y lo vamos a escribir acá. Es la dirección 0x001 00000 y la vamos a poner en binario porque necesitamos ver a qué línea va, a qué byte va y cuál es el tag. Esto en binario es el 0000 0, 0, 0, 0. 0, 0, 0, 1. 0, 0, 0, 0. Vamos a dejar un poquito más de lugar acá.

0, 0, 0, 0. 0, 0, 0, 0. 0, 0, 0, 0. Y adivinen qué. 0, 0, 0, 0. Ya sé que para el siguiente me quedo corto. ¿Bien? Entonces lo que hay que hacer ahora es interpretar esa dirección de memoria. Sé que los 5 bits menos significativos corresponden al campo byte, porque esto ocupa 5. Los siguientes 12 corresponden al campo de línea. 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, hasta acá.

Y los bits más significativos son tag, o sea que esto es... No se debe ver, voy a poner así. Tag igual 1, 0, 0, 0, o sea que el 8, decimal 8... línea 0 y byte 0 eso lo vamos a usar después de todos modos sin saber nada yo podría haber dicho que esto iba a resultar en un miss por calle vacía es decir Cuando yo ejecute esto, la calle va a ir a la línea cero. Va a comparar el tag que está acá con el tag este y le va a dar que esta línea está en desuso. En realidad ahí obviamente me estoy ahorrando un poco de explicación.

En realidad hay unos bits adicionales acá en la calle que dan un poquito más de información sobre la línea. En particular si alguna vez fue usada o no, si está libre o no, y si está escrita o no. Ese es el dirty bit, que bueno, después lo podemos hablar un poquito. Pero entonces al principio cuando decimos que la calle está vacía, los bits que dicen que la línea es válida o que está usada, van a estar todos en cero. Entonces cuando yo trate de acceder a la dirección 0 por primera vez, ese bit va a estar en 0, entonces va a haber un miss. Ya sabemos que lo que está acá lo podemos ignorar porque son datos basura. Lo siguiente va a ser acceder a la dirección B, 0, 0.

B00 va a la dirección... Bueno, esto es algo que tenemos que averiguar, ¿no? ¿En qué dirección cae el B00? O sea, este de acá. Para saberlo, tenemos que saber cuánto ocupa toda la matriz A, ¿no? Porque va a ser de la dirección 0X001, 0, 0, 0, 0, 0, más lo que ocupe la matriz A. ¿Cuánto ocupa la matriz? Voy a borrar esta parte de acá abajo. es bastante fácil la cuenta porque el tamaño de la matriz es 512 por 512 por 4 y esto es bytes 512 por 512 porque es la cantidad de enteros en la matriz y 4 porque cada entero ocupa 4 bytes esto da en total lo pueden hacer así 2 a la 9 por 2 a la 9 512 por 2 a la 9 por 2 a la 2 y usando esta hermosa expresión de impotencias es fácil darse cuenta que esto da 18 más 220 o sea que es 2 a la 20 bytes acá me comí la B en todos lados Esto es un megabyte.

## 00:35:24 – 00:40:23

¿Está bien? Acuérdense que 2 a la 20 es un m. Me gustaría poner algún lado esto. Lo puedo poner bien acá arriba. Esto es una cosa que se tiene que acordar para los ejercicios. k es igual a 2 a la 10. m es igual a 2 a la 20. g giga es igual a 2 a la 30. T tera es igual a 2 a la 40. Después pueden seguir P, Peta, E, H, Hexa. Pero no, eso no lo vamos a usar.

Sí vamos a usar las potencias negativas para las frecuencias y eso, pero eso va a quedar para otro video. Entonces... La matriz está, o sea, cada una 1 megabyte. O sea, que son 20 bits de direcciones. O sea, si son 2 a la 20 bytes, precisás 20 bits de direcciones completo para accederla toda. O sea, tenés 2 a la 20 bytes. O sea que desde una matriz, desde un byte de la matriz hacia el correspondiente en la siguiente, o sea que desde el primer byte de la matriz A hasta el primer byte de la matriz B, va a haber el bit veinteavo modificado. Y el bit veinteavo es este.

O sea que esta dirección de memoria es 0x002 00000. Lo podemos ver en... en binario, que me parece que queda más claro. Si tenemos que la dirección, que la matriz A comienza en esto, que es esta que está acá arriba, pero la voy a hacer de vuelta. 0, 0, 0, 0, 0, 0, 0, 1. 0, 0, 0, 0. De vuelta no me entra. Soy malazo. Tenemos esto y le sumamos otro megabyte. O sea, cuentan, ¿no?

Este es el bit. 4, 8, 12, 16, 20. A ver si le sumo otro 1, 0, 0, 0. Bla, bla, bla, bla, bla, bla, bla, bla. Esto va a dar, hasta acá todos ceros igual. Ya sin ganas de estos ceros. Y acá es 1, 0. O sea que esto da efectivamente 0x 002 00000. Pensar que Sergio Lesmachnau en el práctico 1 hizo una división binaria con 10 veces y 10 bits. Pero bueno.

A mí no me pagan para eso. 0x 002 00000. Está bien, eso es lo que va acá. Entonces, para esta parte del ejercicio, el B00 arranca en 0x00200000. ¿Y por qué me hago esto a mí mismo? Voy a tener que dibujar esto, voy a tener que escribir esto en binario otra vez. 000000010000000. 1, 2, 3, 4. Y ahora tenemos que partir de vuelta, ¿no? Esto es el byte, byte igual 0. 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12.

Hasta acá. Línea también es 0. Y tag, fíjense que es el 1, 0, 0, 0, 0. O sea que es... O sea, es el tag 16. ¿Bien? Entonces, ¿qué pasa acá? Yo busqué el A00, medio mix cayó vacía, cargué todo el bloque que tenía estos bits menos significativos, los puse en la línea 0. Esto es después del paso 1, ¿no?

Y puse tag igual 8 acá. Y llené la línea correspondiente. Esto es después de haber ejecutado el paso I. Luego hago el load de lo que está en la dirección B00 en esto. ¿Y qué pasa? Voy a la calle, le digo quiero esta dirección de memoria. La calle dice, ah, mirá, esto debería ir en la línea 0. Porque fíjate que tiene todos los bits 0 en el campo de línea. Viene acá y compara. ¿Es 8 igual a 16? La respuesta a eso es no. Entonces, ¿qué significa?

Que hubo otro miss.

## 00:40:25 – 00:45:26

Es decir, lo que estamos buscando no está en la calle. Y en este caso por conflicto. ¿Qué quiere decir esto? Que estábamos buscando algo en la calle y no estaba. Había otra cosa y la línea estaba ocupada. Es algo que en realidad era previsible, si se lo piensan. Porque cuando vos vas a buscar algo a calle, el principio de localidad espacial te dice que si vos buscas algo en la dirección A00, de una cierta dirección de memoria, es normal que busques cosas cerquita después. Entonces la calle se aprovecha de eso trayendo un bloque de memoria cercano a la dirección 00.

Pero si el siguiente acceso es en la dirección 0x002, 00000, que en términos de memoria RAM es lejos, por no decir otra cosa, es lejos. Es claro que no va a estar en calle. ¿Se entiende? Yo traje cositas que estaban cerca del A00. Esto no va a estar en calle porque no busqué nunca nada que estuviera acá cerquita. Entonces era previsible que esto diera miss. Pero lo que es problemático de esto, y lo que es lo que vuelve interesante al ejercicio, es que esto... ¿Qué me enjunje de colores que estoy haciendo?

Esto reemplaza... la línea 0. Y acá aparece un concepto nuevo que es el de reemplazo. Cuando yo accedo a algo acá y esa línea está ocupada, yo lo que tengo que hacer es, dependiendo de la función de correspondencia, pero en este caso como es correspondencia directa, lo que hago es tirar lo que había acá. O sea, esto pasa a ser una víctima. La línea de tag 8 pasa a ser una víctima. se saca de la calle y se carga con lo que estoy buscando ahora.

En realidad lo que pasa al ejecutar esto es que se borra la línea que estaba en la calle y se sustituye por la línea de tag 16. ¿Está bien? Eso, en términos de eficiencia, es un bajón. Porque fíjense que estaba toda la calle libre. La calle tiene 128 kbytes. Los otros 120 montonazos de bytes estaban libres. Pero justo como accedí con este patrón de ir al 001, bla, bla, bla, y después al 002, 00, 00, 00, como cayeron los dos en la misma línea, se sustituyen. ¿Está bien?

Hasta acá un bajón. La verdad, este ejercicio es un bajón. Seguimos. 3. Ya obtuvimos de memoria el A00 y el B00. Ahora tenemos que guardar el resultado de la suma en C00. O sea que el siguiente acceso es a la dirección C, a la posición de memoria donde está la componente 00 de la matriz C. Y... ¿En qué dirección es eso?

Bueno, siguiendo exactamente el mismo razonamiento anterior, es un megabyte después del 0x002, 00000, o sea que... Les estoy dando un tiempo para hacerlo a ustedes. 003, 0, 0, 0, 0, 0. Súper fácil, ¿no? 0x003000000. Y... Vamos a escribir esto en binario, porque nos encanta. 0x0000000... 0 0 1 1 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12.

Los siguientes 12 bits también son 0. Con los cuales la línea también vale 0. Y el tag en este caso es... Muchos ceros. 1, 1, 0, 0, 0. Que da 24. Entonces es 16 más 8, 24.

## 00:45:26 – 00:50:28

Esto lo estoy poniendo en decimal. Entonces, a ver si esta historia les suena familiar. ¿Qué pasa con la calle? La CPU le dice, quiero hacer un save a la dirección 0x003, 00000. Y eso, lo que hace la calle es, bueno, tomar esto e interpretarlo como se debe. Dice, esto iría en la dirección 0, en la línea 0. Viene acá, se fija, el tag que tengo guardado es 16 y yo quiero el 24. Entonces claramente eso es un miss de nuevo. Y se va a reemplazar esta línea con lo que venga desde caché. Con lo que venga desde RAM.

Entonces se va a ir a buscar el bloque correspondiente. Memoria RAM. Mejor dicho, se va a ir a buscar esta dirección. Y todo lo que esté cerquita conformando el bloque y guardándolo acá. Y de vuelta vamos a notar que esto es un miss. Nuevamente por conflicto. Conflicto. Bien, ¿me siguen hasta ahí? O sea que hasta ahora que tuvimos que hay acceso al 00, al B00, al C00, los tres cayeron en la misma línea y por tanto dio triple miss.

Ahora, vamos a pisar un poquito el acelerador con esto. Vamos a ver que las siguientes direcciones, los siguientes accesos serían a... 0 1 a b 0 1 y a c 0 1 las direcciones de esto son 0 x 0 0 1 0 0 0 0 4 está allá arriba La dirección del B01 es 0x002, 00004. Y las direcciones del C es 0x003, 00004. Entonces acá no voy a escribir todo en binario de vuelta y calcular las partecitas de la dirección.

porque ya creo que vamos a ir sacando una conclusión que es que en cada iteración del for yo voy a hacer siempre tres accesos y van a quedar siempre la misma línea porque están siempre alineados. Siempre van a estar, va a ser la misma parte final de la dirección y va a variar el inicio que es 001 para la matriz A, 002 para la matriz B y 003 para la matriz C. Entonces Cuando se haga el acceso para la matriz A, la línea que estoy buscando va a tener los datos de la matriz C. Cuando yo haga el acceso para buscar lo que quiero de la matriz B, la línea correspondiente del calle en realidad tiene lo que venía de la matriz A. Cuando yo quiero acceder a la matriz C, la línea de la calle tiene lo que venía de la matriz B.

Y así sucesivamente. Con lo cual... se puede inferir fácilmente que el resultado de la parte B es que yo voy a hacer 512 por 512 por 3 accesos o sea el número de accesos va a ser muy grande acá abajo va a ser 512 por 512 por 3 y el número de hits va a ser 0 porque yo como vida siempre mis mis mis mis mis mis mis o sea que el hit rate en esto es cero porque porque tuvimos mucha mala suerte en como el justo en los tamaños de las matrices en cómo está dispuesta en nuestra función de correspondencia y por lo tanto Tenemos este problema, ¿está bien?

Se acceden las cosas de forma desalineada, siempre generando mis, mis, mis, mis, mis. Hay un concepto en diseño gráfico, es el de jerarquía visual. Y yo no lo domino todavía. Pero bueno, ya lo voy a dominar. O sea, poner títulos, esas cosas. Que no mires el pizarrón después y digas, ¡pah!

## 00:50:28 – 00:55:30

Parte... C. Se propone un cambio en el algoritmo que recorra primero las columnas y luego las filas de las matrices. ¿Esto mejoraría la tasa de aciertos? Y almacenando las matrices por columnas, justifica. O sea, lo que se propone es intercambiar estos for o acceder a a sub ji en lugar a y b sub ji en lugar del ij. Cualquiera de las dos hace lo mismo. La pregunta es si eso mejora los aciertos.

Vamos a ver un poquito qué pasa rápidamente con los accesos en este caso. Vamos a ver que si accedemos a parte C. Si usamos este tipo de... Si se accede primero a las columnas y luego a las filas, los accesos son... Vamos a hacerlos más o menos así, accesos. Bueno, el primer acceso va a seguir siendo A00. Después vamos a ir a B00. Después a C00. Esto es igual.

Después accedemos a A10. Después accedemos a B10. Después accedemos a C10. Después a A10. 2, 0, etc. Esto sabemos que está en la dirección 0x001, 0, 0, 0, 0, 0. Esto sabemos que es la dirección 0x002, 0, 0, 0, 0, 0. Esto sabemos que es la dirección 0x003, 0, 0, 0, 0, 0. Esta no sabemos bien cuándo es, porque esta no la calculé. Esta no la calcule. Esto sería 512 por 4. Me va a dar mal si lo trato de hacer ahora.

001. 512 por 4. Es 2 a la 9 por 2 a la 2. Igual 2 a la 11. O sea que me varía el bit doceavo. me varía el bit doceavo que vendría a ser este puede estar mal pero vamos a suponer que está acá es este o más menos uno no viene mucho al caso 0 1 0 0 0 No, no, no.

Debe ser el... No, me equivoqué. Es 0, 8. 0, 0, 0. 0, 0. Viene del medio. También porque el pin 12A es este, el de acá. No importa. Esto no importa mucho porque en realidad lo que yo quiero mostrar es que esto en realidad no importa. Esta dirección es 0x00100800. Esta es 0x00200800.

Esta es 0x00200... Lo he hecho bien la primera vez, eh. Disculpen por improvisar. 1, 0, 0, 0. 1, 0, 0, 0. 1, 0, 0, 0. Esta es la que viene después. No importa. Lo que quiero mostrar es que lo que habíamos visto en la parte anterior es que se sigue dando. ¿Está bien?

Sigue habiendo una diferencia de... une un Mega entre un acceso y otro dentro del mismo... iteración del loop. Esto es una iteración, esto es otra iteración. Y por lo que vimos, si la distancia es un Mega, cae todo dentro de la misma línea. Capaz que entre iteración e iteración varía el número de línea, que efectivamente acá pasa. Pero cuando yo quiero acceder, el primero siempre da miss porque la calle está

## 00:55:30 – 01:00:32

vacía. Y después lo siguiente es por conflict. Entonces, esto sigue dando no mejora hit rate. Y propone otra mejora que da lo mismo. Dice, y almacenando las matrices por columnas, O sea, almacenando las matrices distinto, se puede ver fácilmente que es equivalente. Este problema, por la manera que accedes, si vos cambias las matrices por columna, te da lo mismo. Es lo mismo que cambiar el orden de los force.

Esta parte la salté un poco porque lo interesante de esto es la parte D. Propongo un diseño de memoria caché que mejore la tasa de aciertos para el algoritmo sin que ello suponga un incremento excesivo en el tiempo de búsqueda en la misma calle. Calcule la tasa de aciertos para este diseño. Entonces, vamos a la parte D, que te pide hacer un nuevo diseño. La pregunta es, ¿qué se puede diseñar dentro de la calle? ¿Qué parámetros tenemos acceso? Si les pedimos esto, no les vamos a dar. Una solución no puede ser, ah, hago una caché tan grande como la RAM. Mirá que bueno mi diseño.

No, porque eso ya sabemos que sale carísimo. Y no es la idea. Con lo que sí podemos jugar es con la función de correspondencia. Perdón, podríamos jugar un poco con el ancho y el largo de la caché. O sea, mientras yo mantenga que la caché tiene 2 a la 12 bytes de capacidad. Podría decir, bueno, hago una calle mucho más chatita y con líneas mucho más largas. Eso sería razonable. Se lo podrían hacer. Es decir, tengo una línea, imagínense, muy grande, pero eso me reduce el número de líneas. Si eso mejora el ejercicio, lo pueden hacer. Y también puede jugar con la función de correspondencia.

¿Está bien? Hasta ahora veníamos trabajando con correspondencia directa. que tenía esa manera de dividir la dirección entre tag, línea y byte. Pero sabemos que en realidad hay otros tipos de función de correspondencia. Tienes la correspondencia totalmente asociativa, que lo que hace es decir, bueno, cualquier bloque puede ir a cualquier línea del caché, por eso el totalmente, O asociativa por conjuntos de n vías. Asociativa por conjuntos de n vías.

En la correspondencia totalmente asociativa significa que cualquier bloque puede ir a cualquier línea de la calle. Entonces, si yo quiero buscar algo en calle, lo que tengo que hacer es buscar en todos los tags de la calle a ver si me encuentro con el tag que tiene la dirección que estoy buscando. Si en alguna de las direcciones está, eso da un hit. No es como correspondencia directa que la dirección tenía una línea fija. Dado los bits de la parte de línea, yo sabía a qué línea de la calle ir a buscar. De todos modos, esto lo podemos descartar porque dice, o sea, cuando te dice sin que esto suponga un incremento excesivo en el tiempo de búsqueda en la memoria KGS, efectivamente para sacar esto.

Porque la tontoma asociativa, si bien está explicado en teórico que se usan memorias asociativas, no se hace algorítmicamente. Esto no es me fijo acá, me fijo acá, me fijo acá. Se hace por hardware. Las comparaciones se hacen todas en paralelo. Pero igual te agrega niveles, cantidades de compuertas en serie que se tiene que propagar para obtener un hit o un miss. Y eso es lo que se llama incremento excesivo de tiempo. La asociativa por conjuntos de N vías... Es en realidad un caso bastante genérico. La idea es que las líneas de la calle se agrupan, voy a hacer unas cuantas más, se agrupan en conjuntos.

¿Sabes qué? Estos primeros dos van a ser el conjunto cero. Acá hay ese conjunto. Las siguientes dos van a ser el conjunto uno.

## 01:00:36 – 01:05:35

las siguientes dos van a ser el conjunto 2 etcétera etcétera etcétera y entonces en este caso la dirección ya no se ya no se clasifica como tag línea y byte sino que se pone tag conjunto número de conjunto y byte ¿Está bien? En este caso, lo que se hace es para buscar una dirección de memoria en la calle, nos fijamos en el número de conjunto, vamos al conjunto correspondiente y nos fijamos en todas las líneas del conjunto a ver si está el tag que yo quiero. O sea, si acá dijera conjunto número 2, yo vendría el conjunto número 2 acá.

Y me fijaría si este tag o este tag coinciden con este. Si uno de los dos tags están presentes en el conjunto, entonces es un hit y lo que yo estoy buscando está en una de estas dos líneas, en la línea que coincidió al tag. ¿Está bien? En realidad es como un punto medio entre lo que es totalmente asociativa y correspondencia directa. Porque lo pueden pensar así. Correspondencia directa es como tener conjuntos con una sola línea. Es lo mismo, es equivalente. Y correspondencia totalmente asociativa es tener un solo conjunto con todas las líneas de la calle.

¿Está bien? Esto que yo hice acá es asociatividad dos conjuntos de dos vías. Cada conjunto tiene dos líneas. Y el ejercicio apunta a que hagamos un diseño de este tipo. Dice, bueno, nosotros tenemos esta situación. ¿Qué podemos hacer para mejorarla cambiando el diseño de la calle? Entonces, acá podemos pensar, bueno, vamos a poner un conjunto de 2 vías, de 4 vías, de 8 vías, de 16 vías. Pero si lo piensan un poquito es medio fácil de darse cuenta que con 4... O sea, en realidad con tres. Lo que necesitamos hacer es que cuando estas tres direcciones vayan a la calle, todas queden guardadas.

Volvamos al caso donde se accedía por filas. o sea esto después del 003 0000 venía el 001 00004 después del 00008 no perdón 4 también y después del 003 00004 lo que yo quiero es que cuando acceda acá la primera vez va a dar miss por la calle vacía que esto de miss también porque estoy buscando algo que está lejos y esto también pero cuando yo acceda acá a uno cero que esto estaba cerca de la dirección anterior de hit entonces vamos a vamos a verlo que si hacemos conjuntos de cuatro vías vamos a estar bien vamos a parte de vamos a poner conjuntos de cuatro vías.

Entonces ahora tenemos que ver cómo se interpreta nuevamente la dirección de memoria. Esta parte del principio va a quedar igual. Está bien, el byte, como la línea sigue siendo 32 bytes, el byte van a seguir siendo 5 bits. Va a seguir yendo de la dirección del byte 0, del bit 0 al 4. Ahora, el número de conjuntos es un poco más poquitito más difícil de calcular que el número de líneas si teníamos todavía esto sigue siendo igual si teníamos 4096 líneas y hay cuatro líneas y cuatro líneas por conjunto Entonces, ¿qué podemos inferir?

Que hay 4096 sobre 4 conjuntos. Van a ver en los otros ejercicios que le llamamos set también, del inglés. ¿Está bien? 4096 sobre 4 da 1024 conjuntos.

## 01:05:37 – 01:10:35

Y vamos a anotar acá también entonces 1024 conjuntos. Entonces ahora para indicarlo ya no preciso 12 bits sino que con 10. Porque el logaritmo en base 2 de 1024 es 10. O mejor dicho 2 a la 10 es igual a 1024. Con 10 bits me da para direccionar el conjunto. Y entonces ahora sí, el tag me queda 17 bits. 10 más 17, 27, más 5, 32. Entonces, no voy a pasar todo a binario, pero vamos a hacer esto rápido. Pueden apoyarse en los, si lo tienen escrito, si no van a tener que saltar de atrás para adelante en el video, para ver las siguientes partes.

Pero es, si la línea era cero, eso significa que los 12 bits de la línea eran cero, si ahora miren los 10 bits menos significativos, van a ver que el conjunto sigue siendo cero. O sea que esto va al conjunto cero, esto sigue siendo tag. igual 8 conjunto igual 0 byte igual 0 esto es lo mismo tag igual 16 conjunto igual 0 byte igual 0 tag igual 24 conjunto igual 0 byte igual 0 sigo esto vuelve a ser tag igual 8 conjunto igual 0 también byte igual 4 tag igual 16, conjunto igual 0, byte igual 4 y hago solo este paro, prometo, tag igual 24, conjunto igual 0, byte igual 4.

Entonces vamos a Estoy haciendo esto más rápido porque, bueno, ya el análisis minucioso y delicado lo hicimos ya para la parte B. ¿Está bien? Esto sería la parte D. Este va a dar miss porque la calle está vacía. Pero lo que va a resultar es que vamos, como estoy yendo al conjunto 0, se va a buscar en memoria el bloque correspondiente y se va a poner en alguna línea del conjunto 0. Vamos a ponerla acá, en el 0.

No importa, ¿no? Va a quedar cargada la línea de tag 8. Ahora, vengo acá. segunda y digo quiero buscar en el conjunto 0 la línea de tag 16. Viene, busco 8, no, esta no está usada, esta no está usada, esta no está usada, o sea que da miss nuevamente. Toda la primera iteración va a dar miss. Y se va a venir y se va a colocar el tag de número 16, el tag 16. en la siguiente línea del conjunto. Recuerden que esto no tiene por qué ir en este orden, pero es lo mismo. El tercer acceso va a ser el conjunto 0 y tag 24.

Venimos al conjunto 0, buscamos en las cuatro líneas, este no es 24, este no es 24. Esto no está usado, esto no está usado, o sea que vuelve a dar miss. y se coloca en la tercer fila del conjunto cero, en la línea del tag 24. Pero ahora, cuando vamos a buscar el A01, recuerden que volví a la versión por filas,

## 01:10:40 – 01:15:45

Voy a buscar ahora sí el byte número 4 del conjunto 0 con tag 8. Vengo al conjunto 0, busco el tag 8 y lo encontré. O sea, por primera vez en este ejercicio, en esta hora y media que voy haciendo esto, creo que no sé cuánto va, pero la calle sirve para algo. Está guardando algo que yo estoy buscando algo que efectivamente estaba en la calle. Solo que ahora en vez de haber ido a buscar el byte 0 como fui a buscar acá, estoy yendo a buscar el byte número 4. En realidad estoy buscando los 4 bytes a partir de ahí. Es un load que te trae 4 bytes. Y esto por fin da un hit. Y el segundo acceso de la segunda iteración es el conjunto 0, tag 16, que también está acá.

vuelve a dar hit y en el tercer exceso estoy buscando el conjunto 0 tag 24 que también está acá y vuelve a dar hit o sea que si en este hit accedía a los 4 bits menos a estos siguientes 4 bytes acá accedía a los 4 bytes de este b también y acá accedía a los 4 bytes del c en la siguiente iteración vamos a hacer una más que es a la dirección 0x001 00008 esto vuelve a ser tag igual 8 conjunto igual 0 y byte igual 8 conjunto 0 byte tag 8 esta aca osea que vuelve a dar hit y estoy accediendo a estos bytes de aca esta bien?

entonces Acá, por ahora, lo que es seguro, esto es mejor que lo que teníamos antes. Esto ya no apesta tanto. La pregunta es, ¿cuál es el hit rate? Bueno, entonces, lo que pueden deducir, lo que se puede deducir es que yo accedo, en realidad, accedo a toda la matriz. Y estoy accediendo en orden. Estoy accediendo al 0, 0, 0. O sea, cuando yo... Perdón, lo que tengo que hacer ahora es mostrar qué tiene esta línea. mostrar qué tiene la primera línea que yo traigo al caché.

Cuando yo hago este miss y me traigo esta línea, yo sé que los bloques de memoria son de... ¿Cuánto eran? De 32 bytes. O sea que traigo desde acá, desde la dirección esta, porque esta línea comienza... Perdón, estoy afuera de la cámara. Esta línea comienza en un conjunto en un bloque perdón porque tiene todos los bits menos significativos en cero voy a ir de acá 32 bits para abajo 32 bytes perdón voy a traer todo esto que incluye como cada byte entero ocupa 8 bytes pero como cada entero ocupa 4 bytes me permite traer 8 enteros o sea que esta línea de acá cuando yo la cargue en el primer acceso voy a tener A sub 0, 0.

A, obviamente no me va a entrar, pero voy a dejar puntitos suspensivos. A sub 0, 1. Puntitos suspensivos. A sub 0, 7. O sea que, ¿qué fue lo primero que pasó? Yo traje... Quise buscar el ASUM 00 en la primera sentencia del programa y me dio MIS. Pero al hacerlo, me traje todo este bloque. ¿Me siguen? Me traje todo este bloque. O sea que los siguientes accesos a A01, A02, A03, A04, A05, A06 y A07, como nadie me reemplazó esta línea, que es lo que pasaba en la parte B, voy a tener 7 hits más.

O sea, por cada MIS... tengo 7 hits en la calle. Porque lo mismo pasa en B. Acá tenemos el B00, el B01, el B07 y C00, C01, C07. Entonces, lo que se puede incluir esto es que, es lo que decía ahí, por cada acceso, por cada miss, se carga un bloque.

## 01:15:50 – 01:17:58

con 8 enteros, con 8 voy a poner ints propiciando 7 hits posteriores y me quedé sin este espacio para el animal que es poner acá en total hit rate Es 7 octavos. ¿Por qué 7 octavos? Por lo que decía allá arriba. De cada 8 accesos que hago, el primero es miss y los siguientes 7 son hits. ¿Está bien? Es bastante mejor que lo que teníamos antes. Esto es 87,5. 0,875. Es un buen hit rate.

¿Está bien? A ver si me faltó algo de este ejercicio. Me parece que no. Traten de pensar un poquito esta parte. Hay que considerar, bueno, hagan el ejercicio de ver que accesa A00, después accesa A07, B07 y C07. Y cuando accedes a A08... cargas otros bloques acá. Y no sé si caen en el conjunto 0 ni en el conjunto 1, pero no importa. Porque una vez que accediste a la 0.7, que te reemplacen esta línea, ya no importa. Porque...

Porque ya no lo vas a usar más. Esto se accede secuencialmente a toda la matriz. Se accede a toda la matriz una sola vez. O sea que una vez que yo me traje esta línea y accedí a todas sus componentes. Se puede reemplazar sin problemas. ¿Está bien? Repasen. Y nos vemos en el parcial. Que cae el 12 de diciembre. Año 2020. Si ven esto en años futuros. No sé cuándo cae.

Hasta luego.
