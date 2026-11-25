---
id: "T07_2020_practico_08_ej01"
curso: "Arquitectura de Computadoras"
categoria: "por_tema"
tema_codigo: "T07"
tema: "Microprocesador 8086 y ensamblador"
tipo: "practico_2020"
anio: 2020
numero: 12
titulo: "Práctico 8, ejercicio 1 — Recursión 8086 (lista enlazada)"
anuncio_docente_2020: "Práctico 9, ejercicio 1"
duracion: "00:35:04"
fragmentos: 7
subtitulos: 497
palabras: 3684
fuente_vtt: "OpenFING/Practico_2020/vtt_originales/2020_practico_08_ej01.vtt"
archivo_jsonl: "OpenFING/Practico_2020/2020_practico_08_ej01_fragmentos.jsonl"
---

# Práctico 8, ejercicio 1 — Recursión 8086 (lista enlazada) (OpenFING 2020)

- **Tema:** T07 — Microprocesador 8086 y ensamblador
- **Tipo:** Clase práctica (2020) | **Año:** 2020 | **Duración:** `00:35:04` | **Fragmentos:** 7 | **Palabras:** 3684
- **VTT original:** `OpenFING/Practico_2020/vtt_originales/2020_practico_08_ej01.vtt` | **JSONL RAG:** `OpenFING/Practico_2020/2020_practico_08_ej01_fragmentos.jsonl`

> **Ejercicio:** numeración de la letra 2023 (Práctico 8, ejercicio 1). En el video el docente lo anuncia como "Práctico 9, ejercicio 1" (numeración del curso 2020). Ver [`README_ejercicios.md`](README_ejercicios.md).


> **Nota para agentes de IA:** Transcripción automática depurada en párrafos sin invención ni corrección académica del texto hablado. Contrastar términos técnicos contra `02_Apuntes_Teoricos/` y citar `id` + marca temporal.

## Índice de bloques (5 min)

| Bloque | Rango | Palabras | Inicio texto |
|---:|---|---:|---|
| `p001` | `00:00:00 – 00:05:02` | 586 | Buenos días. Hoy vamos a hacer el ejercicio 1 del práctico 9 de recursión e... |
| `p002` | `00:05:04 – 00:10:07` | 562 | carácter de fin de cadena, el barra cero. Esto es el paso base de la recurs... |
| `p003` | `00:10:10 – 00:15:09` | 522 | está en DSSI. El índice con el que arranco se guarda en BX. Entonces acá ve... |
| `p004` | `00:15:12 – 00:20:12` | 561 | buffer en cero. Para poder acceder a buffer... Lo que pasa es que necesito ... |
| `p005` | `00:20:14 – 00:25:18` | 413 | ítem de 0 está a partir de la dirección 1000. En la 1001 hay 2 bytes que es... |
| `p006` | `00:25:20 – 00:30:22` | 463 | de lista. ds dos puntos de si más bx es el comienzo del ítem que en el que ... |
| `p007` | `00:30:24 – 00:35:04` | 577 | Es 4, que tampoco es... que sigue siendo mayor o igual a 0, por lo tanto va... |

---
## 00:00:00 – 00:05:02

Buenos días. Hoy vamos a hacer el ejercicio 1 del práctico 9 de recursión en 8086. Este ejercicio no es complicado, pero tiene una letra bastante larga. Lo voy a leer. Y acá está el programita que nos piden hacer. Dice, se dispone de una lista enlazada de caracteres representada mediante un arreglo. Cada elemento del arreglo contiene un carácter y el índice dentro de ese arreglo del siguiente elemento de la lista. La lista vacía se representará mediante un índice con valor negativo. O sea, cuando termina es porque el índice tiene un valor negativo.

Específicamente la variable lista se define mediante esta declaración que es un estructurado llamado ítem que tiene un carácter y un short a siguiente. Y luego tenemos un arreglo llamado lista de n elementos. Entonces acá, antes de ver la rutina que queremos hacer, vamos a ver un poquito la estructura esta, cómo es que está en memoria. Cada elemento ocupa tres bytes. Un byte para el carácter. Y dos bytes para... indicar el siguiente índice dentro del arreglo entonces acá yo puse supónganse que en la memoria para cierto segmento a partir del desplazamiento 1000 por ejemplo arranca la lista entonces el ítem de 0 ocupa las primeras tres posiciones de memoria a partir de esa dirección donde acá está el carácter y acá está el índice al siguiente elemento.

Luego viene ítem D1, que también ocupa tres lugares, luego ítem D2, que también ocupa tres lugares, ítem D3 y así sucesivamente hasta completar los n elementos. Entonces, ¿uno cómo haría una cadena con esta estructura? Bueno, por ejemplo, puedo tener que arranco en el ítem D0 y tengo una letra, por ejemplo la H, Y luego en el índice indico dónde continúa esta cadena. Por ejemplo, podría ser la posición 4. Entonces, si yo quiero que mi estructura de lista represente la frase hola, en la posición 4 tendría que poner la hola. y supónganse que yo digo que ahora sigue en la posición 2 en la posición 2 estaría la L y supónganse que en la 1 está la A y como acá termina pondría un valor negativo que dice que es lo que indica el fin de la cadena.

Por ejemplo, menos 1. Entonces, esta estructura me permite mantener un orden de los elementos a partir de los índices. O sea que yo voy obteniendo el dato a partir del campo C y el siguiente elemento en la lista a partir del campo siguiente. Si arranco en este ejemplito en la posición 0 tendría una H, luego tengo que ir a la posición 4 Tengo la O, luego la posición 2, tengo la L y luego a la posición 1 y tengo la A. Y como ahí dice "-1", ahí terminaría ese string y quedaría hola. Bien, entonces tenemos esta función que nos dan ya.

Implementada en alto nivel que se llama construir cadena, que construye una cadena de caracteres representada de acuerdo a la convención del lenguaje C, o sea, aquí Z es una secuencia de caracteres terminada por el código nulo, barra cero o nulo. y carga es en el buffer ese de destino el contenido de la lista o sea tiene que seguir la secuencia e ir copiando los valores la rutina se llama construir cadena recibe un índice y el buffer de destino y vamos a ver que es una función recursiva lo que hace es se fija si el índice es menor a cero en ese caso guarda en el buffer

## 00:05:04 – 00:10:07

carácter de fin de cadena, el barra cero. Esto es el paso base de la recursión. Si no estoy en el paso base, que es cuando terminé de recorrer la cadena, es porque voy a estar en el paso recursivo. En ese caso copio en la dirección apuntada por buffer el contenido del carácter de la lista en la posición índice. Y llama recursivamente a sí misma, pasándole ahora como índice el siguiente del elemento actual.

O sea, se fija en lista de índice, el campo siguiente tiene el siguiente índice que debo tratar y ahora la posición donde tiene que grabar el carácter que va a procesar es en la posición buffer más uno. Entonces si yo en este mismo ejemplito tengo esto en la memoria y tengo por acá arranca mi buffer, supónganse el buffer arranca acá Se llamaría construir cadena inicialmente pasándole 0 como índice y buffer como la posición. Supongamos que esa es la posición 0x2000. Índice es 0, así que no es menor a 0, así que va a ser el paso recursivo.

Va a poner en buffer el contenido de la posición 0 Acá voy a ir poniendo cuánto vale índice en este momento. Índice en este momento vale 0. El carácter en la posición 0 de este arreglo es la h y lo pongo en buffer. Entonces acá va a poner una h. Luego va a llamar recursivamente a la función pasándole el siguiente. El siguiente para el índice 0 es 4. entonces se llama la rutina ahora pasándole 4 como índice y moviendo un lugar el buffer o sea poniendo esta ubicación cuando vale 4 se fija en la posición 4 el siguiente índice es 2 así que no es menor a 0, por lo tanto copia el carácter que es una O y lo pone acá.

Nuevamente se fija cuál es el siguiente, el siguiente dice que es 2, así que se llama recursivamente la función, ahora pasándole 2 como índice y corre otro lugar, buffer, lo pone acá. El índice en 2 no es menor a 0, Así que copio el valor, que es una L, y lo pone acá. Y el siguiente ítem es 1. Se llama recursivamente otra vez, corriendo otra vez un lugar buffer. Ahora en la posición 1, que no es menor a 0, así que de vuelta estoy en el paso recursivo, es una A, así que copio la A.

y ahora índice es menos 1 se vuelve a llamar a la rutina recursivamente pero ahora pasándole menos 1 como índice así que ahora si entra en el paso base porque índice es menor a 0 por lo tanto guardan el buffer que lo había corrido también un barra cero y se va y retorna y cuando retorna vuelve de la recursión que no tiene nada más para hacer, que retorna, que retorna, que retorna, que retorna y que al final termina y terminamos teniendo el string hola terminado en barra cero a partir del buffer. Bien. Entonces lo que nos piden es compilar esta función en assembler de 8086.

Recuerden tener la cartilla. Y nos dan los siguientes datos sobre cómo se pasan los parámetros, estos parámetros. Nos dicen que el parámetro índice lista se pasa en el registro BX y la variable lista está apuntada por DSSI. O sea, la variable lista, que arranca acá,

## 00:10:10 – 00:15:09

está en DSSI. El índice con el que arranco se guarda en BX. Entonces acá vemos cómo podría ser una llamada. Por acá tengo definido mi buffer en algún lado. Esta es la parte de definición de datos. Y por acá arranca el que llama, el main, digamos. Que carga en BX un valor inicial para índice. En el ejemplito que puse arrancaría en 0 el índice. carga momentáneamente en AX el offset de buffer, porque no se puede pushear una constante.

Ahora sí lo pushea porque el desplazamiento se pasa por la pila, el parámetro buffer destino se pasa en la pila como un desplazamiento respecto al segmento apuntado por S y la función no retira este parámetro del stack. Entonces se llama, cuando quiero llamar a la rutina a construir cadena, cuando vuelvo tengo que retirar el parámetro del stack. Porque la convención para este ejercicio es que este desplazamiento se pasa por el stack y la rutina no lo retira del stack. El encargado de retirarlo del stack es el llamador. Así que una llamada a la función se realiza mediante los siguientes pasos. Se asigna el valor del parámetro índice lista al registro BX. Se coloca buffer destino, desplazamiento con respecto a S, en el tope de la pila.

Son estas dos instrucciones. Se llama a la rutina construir cadena y una vez que terminó se retira el parámetro buffer destino de la pila. O sea, se hace un pop para quitarlo. Así que vamos a compilar esto en 8086. Y no me dicen nada sobre si tengo o no que preservar los registros. Este programa lo que tiene es que una vez que se llama a la función recursiva, cuando vuelve no hace nada más. Por lo tanto, eso me da ciertas libertades y no tengo por qué mantener todo el contexto, si no quiero. porque después no voy a hacer nada.

Si no me piden explícitamente que tengo que mantener todos los registros, bueno, decido yo qué hago. Tengan siempre cuidado cuando no mantienen el contexto que no vayan a corromper un registro que después lo van a usar más adelante. Así que vamos viendo. Acá voy a ir escribiendo el programa y podemos ir viendo lo que hay en la memoria, en la pila. a medida que se va ejecutando el programa. Así que vamos a suponer que por acá está el stack. Por acá arriba están las direcciones más altas de memoria. Por acá están las direcciones más bajas.

Y por acá arranca el stack que va para abajo. Bien. Entonces, bueno, por acá voy a escribir el programita. Es construir cadena. Proc. Cuando me llaman ponen el offset del buffer. el offset del buffer y hacen el call. O sea que por acá está la dirección de retorno. El stack pointer entonces cuando arranca la primera vez mi rutina está apuntando por aquí.

Recuerden que va bajando el stack pointer a medida que hago push y cuando hago pop lo recupero. Y bueno, lo primero que me pide es preguntar si el índice es menor a cero. En ese caso tengo que poner

## 00:15:12 – 00:20:12

buffer en cero. Para poder acceder a buffer... Lo que pasa es que necesito obtener este dato que está acá. Que está un lugar arriba en el stack. Entonces, lo que voy a hacer es retirar la dirección de retorno en algún registro temporal, en AX. Y... retirar el desplazamiento del buffer del stack. Por ejemplo, en DI.

Entonces, en DI tengo el desplazamiento del buffer. Pero la letra me dice que no tengo que retirar los parámetros del stack. Así que los vuelvo a colocar otra vez y dejo todo como estaba. Porque explícitamente me piden que no retire los parámetros del stack. Así que lo único que hago es lo saco momentáneamente para obtener el valor. En AX momentáneamente está la dirección de retorno. En DI ahora tengo el desplazamiento del buffer. Y dejo todo como estaba. Esto lo sacó y volvió SP, quedó apuntando hasta acá. Porque dice pop a X, pop de Y. Y ahora los vuelvo a colocar otra vez.

Push de Y. Recuerden que sea esto en orden inverso. Push de Y, push a X. Así que esto deja todo el stack exactamente como estaba, pero... En DI tengo el desplazamiento al buffer. En AX tengo la dirección de retorno, pero esa igual no importa. Bueno, entonces ahora sí puedo compilar esta parte. Si índice es menor a cero. En BX tengo índice. Porque eso era parte de la llamada.

No puedo tocar BX porque en BX está el índice. O sea, no lo podría romper. Lo que puedo hacer ahora acá entonces es comparar CMP, BX, 0. Y quiero que si es mayor o igual, entrar al paso recursivo. Y si es menor, 0. hacer esto. Entonces voy a escribir si es mayor o igual salto a esta parte, así puedo escribir este código directo. j, g, el c. Así que si es menor es porque estoy en el paso base, en ese caso tengo que poner en el buffer el carácter cero.

Eso lo hago accediendo a memoria, MOV. El buffer está en el segmento ES. Y el desplazamiento, tengo que grabar un byte, así que tengo que indicarle que es un byte. MOV byte PTR de ES, dos puntos, BX. Eso estaría grabando esto. Tengo que indicar el byte PTR porque hay ambigüedad en este caso y tengo que indicar si quiero grabar una palabra de contenido cero o un byte de contenido cero. En este caso es un byte de contenido cero.

Una vez que hice eso puedo retornar. No hace nada más la rutina. Después de acá No hay nada más de código, así que puedo retornar. Cuando retorno, si estoy en ese caso, lo que haría es el red saca la dirección de retorno y deja el stack pointer apuntando al offset buffer para que lo quite el llamador. Si no, es porque estoy en el paso recursivo. Estoy aquí. En ese caso tengo que cargar... el carácter asociado al ítem índice de la lista.

Para esto, en alto nivel se escribe así nomás, pero en bajo nivel tengo que calcular cuál es el desplazamiento respecto del comienzo de la lista hasta llegar a la posición lista de índice para luego poder conseguir C. Entonces para eso hay que tener en cuenta que cada ítem consume 3 bytes. Por eso eran estas direcciones. Suponiendo que arrancaban la dirección 1000,

## 00:20:14 – 00:25:18

ítem de 0 está a partir de la dirección 1000. En la 1001 hay 2 bytes que está el siguiente índice. En la 1003 está lista de 1. Arranca el ítem 1 de la lista. En la 1006 arranca el ítem 2 de la lista. En la 1009 el ítem 3. O sea, cada ítem ocupa 3 posiciones. Por lo tanto, yo tengo que multiplicar índice por 3 para en bajo nivel obtener la dirección de comienzo del ítem y décimo. Y bueno, para eso puedo, por ejemplo, copiar en AX el valor del índice puedo correr un lugar a la izquierda el índice que está en BX SHL BX,1 corro un lugar a la izquierda o sea que ahora acá tengo índice por 2 Si yo a eso le sumo ax, que tiene índice, estoy calculando índice por 3.

Así que hago add bx, ax. Entonces ahora bx es igual a índice por 3. Y eso es lo que... me indica la dirección donde está el byte que quiero cargar. Como no puedo copiar de memoria a memoria, tengo que usar algún registro temporal. Por ejemplo, CL. Y la estructura Está en DSSI. Ahí es donde arranca y le voy a sumar BX.

Así que BX más SI. Recuerden que DS es el segmento por defecto. Y esto es lo que tengo que copiar. Perdón, acá me equivoqué. Acá no es BX. Acá es DI. Porque el desplazamiento de buffer está en DI, no en BX. Ahora sí. Esta instrucción era esta. Pone nulo en el contenido de buffer. Entonces es en DI.

Recuerden que... en DI de HelloSetDebuffer. Y entonces ahora sí, tengo que copiar MOV ES dos puntos DI coma CL. Eso termina de grabar en buffer, manda a grabar en buffer el contenido de lista de índice punto C. Y ahora lo que tengo que hacer es llamar a construir cadena con lista de índice, punto siguiente y buffer más uno. El índice es el que se tiene que poner en BX. Y buffer más uno es el que se pasa por stack.

Así que grabo buffer más uno. Es inc de ahí. Ahí. Lo pulleo. Y ahora cargo en BX el próximo índice. Voy a hacer la misma llamada con el mismo orden, así que vamos a hacer el push después. Voy a poner acá MOV BX, coma.

bx más si más 1. ¿Por qué bx más si más 1? Porque ds dos puntos si es el comienzo

## 00:25:20 – 00:30:22

de lista. ds dos puntos de si más bx es el comienzo del ítem que en el que estoy trabajando y si a eso le sumo 1 ahí estoy apuntando al siguiente índice. Y ahora sí voy a pushear el índice el desplazamiento de buffer que estaba en DI, al que fue incrementado, así que hago push DI y ahora sí puedo hacer el call a construir cadena. A la vuelta de la llamada recursiva tengo que quitar el parámetro del stack, porque la letra me dice que el llamador es el encargado de quitar el parámetro.

Así que lo retiro haciendo un pop de i. Y después no tengo nada más, así que puedo retornar recta. Y acá terminaría la rutina. Construir. Entonces veamos cómo funcionaría con este ejemplito. Vamos a probar a ejecutarlo con este ejemplito. En BX... arranco poniendo 0 que es donde arrancaba mi rutina así que podríamos decir que arranco con bx igual a 0 bueno pongo el offset de mi buffer lo guardo en el stack y hago call a construir cadena Mi rutina retira a x y retira en dy el buffer.

Así que dy es igual a offset buffer. Y luego deja el stack como estaba. Compara bx con 0, si es mayor o igual va al else, que es lo que tiene que hacer porque todavía no llegamos al paso base. Así que salta al else, que me olvidé de ponerlo, así que eso es importante, pero el else va acá. Salta al else. El LC lo que hace es en AX poner BX. Eso fue lo que dijimos es el truquito para multiplicar por 3. Corro a la izquierda BX que multiplica por 2 y le suma AX que tenía BX.

O sea que en definitiva BX que es el índice termina quedando con índice por 3. Carga en CL el contenido de DS1. Dos puntos SI, que es donde arranca la lista, más el índice. En este caso, como era 0 BX, es 0. Así que carga en CL la H. Luego guarda en S dos puntos DI, que está apuntando acá, lo que tenía en CL, que es la H, así que pone la H. Incrementa de Y, carga en BX el contenido del próximo índice, que era esta base más 1, o sea el 4. Así que ahora BX tiene 4.

Puyea de Y. que tiene el desplazamiento de buffer más uno y llama a construir cadena, o sea que al pujear ahora acá DI tengo buffer más uno acá y acá tengo otra nueva dirección de retorno. Esta dirección de retorno es de este col, esta dirección de retorno es de este col. Arranca de vuelta ahora por acá, hace de vuelta lo mismo, otra vez obtiene DX que

## 00:30:24 – 00:35:04

Es 4, que tampoco es... que sigue siendo mayor o igual a 0, por lo tanto va al LC. Ahora como tiene 4, tiene que hacer 4 por 3, que es 12. Por lo tanto va a la posición doceava, que acá en EXA es la 1000C, y toma la letra O y la pone en CL. Eso es lo que graba en el buffer de destino, que ahora está apuntando a la siguiente carácter, así que pone la O. Incrementa de Y para que el buffer ahora esté un lugar más arriba. Carga ahora sí la base que era ese Y con BX que valía 12, porque era 4 por 3, 12, más 1, 13. Y ese es este, toma este valor que es 0. Así que BX, no, perdón, es...

Sí, es 0. No, tomé mal. Es 2, perdón. Es 2. Acá está. Estoy mirando la O. Acá. Es 2 ese valor. Así que BX. Ahora vale 2. Pushé a DI. Esto era SBUF más 2.

Guarda la dirección de retorno al hacer el call. Que otra vez es la misma. Y bueno, vuelve a repetir. Ahora lo mismo. Hace exactamente lo mismo pero ahora con el 2. Así que pone la L. Y pone bx en 1. Esto lo hago más rápido porque es lo mismo. Acá es buff más 3. Y dir otra vez.

Cuando el índice es 1, agarra el a. Pon el a. Y cuando toma el índice es menos 1. Así que ahora bx es igual a menos 1. En el stack incrementa ADI. En BX cargo menos 1. Cuando puse ADI ahora es buff más 4. Ese es el valor que está. Guardo otra vez la dirección de retorno cuando se hace este call. Que nuevamente es esta. Y ahora... Lo que cambia es que cuando ahora acá obtiene esta comparación, BX vale menos 1.

Así que este salto, que es saltar si es mayor o igual al ELSE, no se toma porque vale menos 1. Y por lo tanto graba en el buffer, graba el carácter 0, que es el barra 0. y retorna. Este es el paso base. Cuando retorna, quita, vuelve, toma esta dirección de retorno que es acá. Así que vuelve acá. Y el stack pointer que estaba apuntando acá, sube por el red y queda apuntando acá.

Se sacó la dirección de retorno, ahora se hace este pop de ahí que saca este dato del stack y se retorna. Y el retorno es acá otra vez, porque esta dirección de retorno era acá. Entonces se quita la dirección de retorno, se ejecuta este pop y se quita este dato. Y si esto se repite así, hasta que llega la última, lo que era la primera recursión, que ahora sí, cuando hace el ret, Esta dirección de retorno es acá. Así que el stack pointer queda apuntando acá y la rutina sigue ejecutando por acá. El main, que ahora hace este popa x y termina de limpiar el stack.

Bien. El ejercicio no lo pide, pero podríamos calcular cuál es el consumo del stack. Bueno, eso fue lo que... lo que fui dibujando acá en este caso. El paso base consumió 4 bytes, que era el desplazamiento, el parámetro que se pasó por el stack y la dirección de retorno. Y cada uno de los pasos recursivos también ocupó 4 bytes. Dos para el desplazamiento del buffer y dos para la dirección de retorno. Bien.
