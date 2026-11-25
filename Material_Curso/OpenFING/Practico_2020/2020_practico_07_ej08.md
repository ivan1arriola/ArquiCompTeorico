---
id: "T07_2020_practico_07_ej08"
curso: "Arquitectura de Computadoras"
categoria: "por_tema"
tema_codigo: "T07"
tema: "Microprocesador 8086 y ensamblador"
tipo: "practico_2020"
anio: 2020
numero: 11
titulo: "Práctico 7, ejercicio 8 — Búsqueda de string en 8086"
anuncio_docente_2020: "Práctico 8, ejercicio 8"
duracion: "00:29:32"
fragmentos: 6
subtitulos: 402
palabras: 2731
fuente_vtt: "OpenFING/Practico_2020/vtt_originales/2020_practico_07_ej08.vtt"
archivo_jsonl: "OpenFING/Practico_2020/2020_practico_07_ej08_fragmentos.jsonl"
---

# Práctico 7, ejercicio 8 — Búsqueda de string en 8086 (OpenFING 2020)

- **Tema:** T07 — Microprocesador 8086 y ensamblador
- **Tipo:** Clase práctica (2020) | **Año:** 2020 | **Duración:** `00:29:32` | **Fragmentos:** 6 | **Palabras:** 2731
- **VTT original:** `OpenFING/Practico_2020/vtt_originales/2020_practico_07_ej08.vtt` | **JSONL RAG:** `OpenFING/Practico_2020/2020_practico_07_ej08_fragmentos.jsonl`

> **Ejercicio:** numeración de la letra 2023 (Práctico 7, ejercicio 8). En el video el docente lo anuncia como "Práctico 8, ejercicio 8" (numeración del curso 2020). Ver [`README_ejercicios.md`](README_ejercicios.md).


> **Nota para agentes de IA:** Transcripción automática depurada en párrafos sin invención ni corrección académica del texto hablado. Contrastar términos técnicos contra `02_Apuntes_Teoricos/` y citar `id` + marca temporal.

## Índice de bloques (5 min)

| Bloque | Rango | Palabras | Inicio texto |
|---:|---|---:|---|
| `p001` | `00:00:00 – 00:04:56` | 586 | Buenos días, ahora vamos a hacer el ejercicio 8 del práctico 8, que dice lo... |
| `p002` | `00:05:00 – 00:10:03` | 358 | mientras que texto de pos sea distinto de nulo y cuando no lo voy encontran... |
| `p003` | `00:10:05 – 00:15:11` | 420 | de pos3 Ahí hacemos el break. Si llegué al final de texto y no encontré el ... |
| `p004` | `00:15:11 – 00:20:08` | 501 | compara el byte. Porque los caracteres ocupan un byte cada uno. Entonces, n... |
| `p005` | `00:20:14 – 00:25:08` | 408 | Si esto da cero es porque terminé y tengo que retornar pos. Así que acá pue... |
| `p006` | `00:25:16 – 00:29:32` | 458 | Ahora coloco la poscondición, que es inc, bx, y salto. a por uno. Bien. Lo ... |

---
## 00:00:00 – 00:04:56

Buenos días, ahora vamos a hacer el ejercicio 8 del práctico 8, que dice lo siguiente. Considere la tarea de determinar si un string es parte de un texto, retornando la posición de comienzo de la primera ocurrencia o el valor menos 1 si el string no se encuentra. El largo de ambos es variable, siendo el del string buscado menor o igual que el del texto. El caracter especial null marca el fin del string buscado y el final del texto. O sea que son textos ASCII Z terminan en un barra cero. Entonces la parte A nos pide implementar en un lenguaje de alto nivel la función short suv str que recibe un puntero a texto y un puntero a buscado, o sea un puntero al comienzo del texto y un puntero al comienzo del substring a buscar, que realice la tarea descripta previamente.

Entonces vamos a resolver primero esta parte y después seguimos leyendo las otras partes. Entonces lo que tenemos que hacer es, tenemos En la memoria un string que arranca a partir del puntero a texto y un substring que queremos buscar. Entonces el algoritmo, hay varias maneras de implementar esto, pero un algoritmo podría ser ir llevando dos punteros. Uno que arranca por aquí. y otro puntero en rojo que voy a utilizar para ir comparando. Entonces, arranco en el primer carácter del texto. y en el primer carácter del texto buscado.

Si el elemento del texto es barra cero es porque terminé y no encontré el substring. Si no es el fin de string entonces arranco a comparar con el texto buscado. Si estos caracteres son distintos es porque no arranca el substring acá. Entonces Pasaría a la siguiente posición. Arranco con la S. La S no es barra cero. La S no es T. Así que tampoco me sirve. Paso al siguiente. La T no es barra cero, así que sigo buscando. Y la T es igual a la T. Entonces ahora empiezo a mover momentáneamente este puntero.

Para ver si... El siguiente carácter coincide. La E es igual a la E. Así que coincide. Por ahora sigo bien. Muevo un lugar más este puntero. Y hay otra E. Faltaría un espacio tal vez. Pero bueno, supóngase que el texto está así sin espacios. Hay otra E. Que la comparo con la X y son distintos. Por lo tanto no es un substring que arranca aquí. Entonces tengo que ir para atrás.

Y volver a empezar, no era este, así que empiezo a buscar ahora acá, por esta E. Esta E no es igual a esta T, así que me muevo y me voy moviendo así hasta que llego a esta posición, comparo esta T con esta t son iguales. Entonces empiezo a moverme para ir viendo si realmente es el substring. Comparo la e con la e y son iguales. Comparo la x con la x y son iguales. Cuando vengo acá, este es barra cero y por lo tanto terminó la comparación. Así que encontré el texto a partir de esta posición.

Si el texto no estuviera, en vez de ser text fuera otra cosa y que no ocurra acá, seguiría moviéndome Por aquí, hasta que llego al barra cero y ahí determino que no fue encontrado. Y por lo tanto, en ese caso, la letra me dice que tengo que retornar menos uno. Bien, entonces vamos a implementar esa idea del algoritmo. entonces para eso hago un bucle for short pos es igual a cero

## 00:05:00 – 00:10:03

mientras que texto de pos sea distinto de nulo y cuando no lo voy encontrando tengo que ir moviendo la posición pos más más Entonces ahora implementaría el segundo bucle que empieza a comparar buscado contra el texto. Y recuerden esto que comenté de que yo voy a ir moviendo la posición, le voy a ir moviendo comparando con cada uno de los ítems.

Entonces para eso probablemente me convenga tener una variable temporal donde copio el valor con el que estoy en pos en este momento. A ese le podemos llamar Esta es una posición 3. Es igual a pos. Esto es para no perder pos cuando lo vaya moviendo uno a uno. Y ahora voy a ir comparando con otro bucle interno. For short pos 2 es igual a 0. mientras que buscado de pos2 no sea nulo y ahí y a medida que me voy a ir moviendo voy a querer ir actualizando esta posición también, que es la que voy comparando.

Así que también movemos Ahora lo que tengo que hacer es comparar texto en la posición pos3, que arranca en pos, con buscado en la posición pos2, que arranca en cero. Si son distintos es porque no lo encontré y tengo que salir del bucle. Y si son iguales es porque termine... porque tengo que seguir comparando. O sea, que están siendo iguales. Así que ahí... Digo, sí.

Buscado... Perdón, texto. De... POS3. No es igual... ha buscado depósito 2. En este caso salgo de este bucle porque no lo encontré. Y acá en realidad ya puedo poner la condición de fin. No necesito ponerla acá. La puedo poner directamente acá y ya retornar. Así me ahorro. Ya puedo preguntar acá mismo.

Buscado de POS2. Si es igual, igual a null. Ahí ya puedo retornar. Vamos a correr con esto. Ya lo puedo retornar. Tengo que retornar la posición donde arrancó a ser compatible. Así que pos. Entonces como voy a hacer eso, ni siquiera necesito poner esta condición acá porque la puse para aquí y ya retorno pos y ahora sí acá puedo preguntar if buscado de pos2 es distinto de texto

## 00:10:05 – 00:15:11

de pos3 Ahí hacemos el break. Si llegué al final de texto y no encontré el substring, entonces tengo que retornar "-1". Así que acá ponemos return . Así que esto lo dejamos un poquito más prolijo. Y acá pongo pos y pos . Bien. Entonces ahora pasamos a la parte B, que dice lo siguiente.

Compilar la rutina de la parte A en Assembler de 8086, considerando que DSDI apunta a la base del texto, o sea, a donde comienza texto, y DSDI a la base de buscado, el substring a buscar. Y que el resultado se tiene que retornar en AX. Eso es lo que nos dice. Así que empezamos a compilar esto. Creamos una subrutina.

Substrproc. y tengo un bucle que se compila colocando la inicialización, luego la condición del bucle, el código del bucle y antes de retornar se compila la poscondición que es posmasmas en este caso. Así que voy a tener que asignarle alguna variable a pos. me conviene utilizar algún registro que pueda direccionar memoria. ¿Por qué? Porque yo voy a estar leyendo en la memoria a partir de DSSI.

Esa es la base del texto y le tengo que ir sumando la posición donde estoy. Cada elemento de texto es un carácter que ocupa un byte. y puedo usar, por ejemplo, BX para direccionar el desplazamiento. Si bien usualmente BX es el que se usa como base y SI o DI como desplazamiento, como índice, en este caso la base ya me están diciendo que es DSSI, así que voy a usar BX como índice. Así que voy a poner XOR BX, BX Y esto es pos igual cero.

Ahora tendríamos que preguntar si texto de pos es distinto de nulo. Así que acá vamos a ponerle for uno porque tenemos dos bucles. Le vamos a poner distinto nombre de etiqueta a cada uno de los bucles. A este le vamos a poner for1. Y aquí lo que tenemos que comparar es si el contenido de el byte apuntado por texto, que es de ese SI indizado por pos, si eso es distinto de nulo. Así que comparamos. Y acá es importante no olvidarse de indicar el tamaño de la comparación.

¿Por qué tengo que indicar que es byteptr? Porque estoy comparando con una constante, con un inmediato, y hay dos variantes de la instrucción que compara. Una que compara byte y una que compara palabra. Entonces le digo en el código assembler que la variante que quiero usar es la que

## 00:15:11 – 00:20:08

compara el byte. Porque los caracteres ocupan un byte cada uno. Entonces, nulo, que es cero. Comparo BytePtr con cero. Si no es cero, JumpNotZero, voy a una etiqueta que voy a inventar ahora que se llama sigo, que quiere decir que no salgo del bucle. Y si sí es cero es porque terminé y por lo tanto tengo que retornar "-1". Y lo tengo que retornar en ax. Así que en ese caso puedo poner mov ax, "-1", y ret.

Así que cuando texto de pos sea nulo no va a saltar acá porque va a ser distinto de cero esta comparación. Va a cargar a x con menos 1 y va a retornar de la rutina. Si no, es porque estoy en sigo. Y quiere decir que entré acá adentro. Entonces acá tengo esta variable temporal que le llamé pos3, que se tiene que cargar con pos, que es bx. Y acá tengo dos maneras para guardar la posición. Podría usar el stack, hacer push y guardar pos, porque acá adentro no se usa pos, solo se usa... Acá es pos2. No se usa pos.

O puedo cargarlo en un registro que no esté usando y después recuperarlo ahí. Por ejemplo, lo puedo copiar a CX. Así que acá MOV CX, BX. Acá respaldo POS. ¿Por qué hago esto? Porque cuando quiera, ahora es como que voy a hacer un renombre de los registros. O sea, ahora CX en realidad tiene POS y ahora BX lo voy a resignificar. Porque ahora BX lo voy a usar como POS3, que es el que voy a usar para acceder a memoria.

Recuerden que yo no puedo, si digo que CX, por ejemplo, sea POS3, después no puedo acceder a memoria a través de él. Así que ahora empiezo a compilar el for2, que lo que hace es inicializar esta variable con 0, el segundo for. ¿Y qué registro me va a servir? Uno similar, con similares características al que usamos para direccionar texto. que viene a ser BP. Recuerden otra vez, mirando la cartilla, miren la cartilla que acá se explica, cómo se puede direccionar memoria, está abajo en la cartilla. Ustedes pueden usar BX o BP más SI o DI más un inmediato. Entonces yo uso BX y SI para direccionar texto. Y voy a usar BP más DI para direccionar buscado.

Así que BP va a ser POS2. Acá no puse ninguna condición en el for, así que simplemente voy a poner la segunda etiqueta. For dos. Y empiezo a compilar este if. Si buscado de pos dos es igual a nulo. Eso es parecido a esta condición. Pero en vez de contexto de pos, es con buscado de pos dos. Así que nuevamente tengo que hacer una comparación. Usando byte ptr. porque quiero comparar un byte y no una palabra.

Y ahora uso BP, que es POS2, que es el índice, más DI, que es la base de buscado. Y eso lo comparo con nulo, que es cero.

## 00:20:14 – 00:25:08

Si esto da cero es porque terminé y tengo que retornar pos. Así que acá puedo hacer un jz, si es cero, a salir del bucle, irse por acá y retornar, salir fuera del bucle. Lo podemos llamar una etiqueta fina, por ejemplo. Bien. En esa etiqueta FIN voy a tener que retornar el valor que tenía guardado en CX. Si no, Tengo que preguntar si buscado de POS2 es distinto de POS3. Para que en ese caso hacer el break.

Pero no puedo comparar memoria a memoria. Esa es una de las restricciones de 8086. Así que tengo que cargarlo en algún registro auxiliar primero. Así que voy a hacer un mod. Registro que no estoy usando. Por ejemplo, DL con BP. más DI. Y acá no tengo que indicarle el byte PTR porque DL ya es un registro de 8 bits. Así que no hay ninguna ambigüedad y el ensamblador ya sabe que tiene que usar la variante de la instrucción que accede a byte y no a palabra.

Así que cargo en DL buscado DPOS2 y lo puedo comparar con texto de POS3. Esto lo está comparando con texto de... es la parte que dice if buscado de pos2 es distinto de texto de pos3. Acá de vuelta no le pongo el byte ptr porque estoy comparando con tl.

Si son iguales tengo que hacer un break. Que el break lo que va a tener que hacer es salir de este for y volver para aquí. Así que si no son iguales, jump not equal, puedo poner una etiqueta que se llame break. Si son iguales entonces vuelve para acá que lo que tiene que hacer es incrementar pos2 e incrementar pos3. Para incrementar pos2 estoy usando BP, así que sería INC BP. Para incrementar pos3 estoy usando BX, así que sería INC BX.

Y una vez que estoy ahí, tengo que saltar al comienzo de este bucle que vuelve a comparar ahora con la nueva posición. Así que hago un salto a for 2. Ahora sigo acá porque se me quedó chico el pizarrón, pero ahora acá lo que viene es... el break. ¿Qué hago cuando no son iguales? Cuando no son iguales tengo que recuperar bx. Porque yo acá empecé a usar bx como pos3 y dejé en cx el valor que tenía pos y lo tengo que volver a su lugar.

Así que ahí hacemos mov, el opuesto, bx,cx. Esto es recupero.

## 00:25:16 – 00:29:32

Ahora coloco la poscondición, que es inc, bx, y salto. a por uno. Bien. Lo que me queda para terminar es cuando termino, o sea, cuando estoy adentro de este bucle del bucle interno y llegó a que buscado de POS era nulo. Que eso lo estaba compilando acá. Comparé byte PTR, BP más DI con cero.

Eso comparaba buscado de POS 2 con nulo. Y si son iguales lo mandé a saltar a una etiqueta que se llama FIN. Y en ese caso tengo que retornar POS. Pero en este punto pos está en cx, porque lo había respaldado acá. Así que tengo que poner mov bx. Bueno, está en cx, pero de hecho tengo que retornarlo en ax, porque la letra me pide que lo retorne en ax. Así que puedo hacer mov ax, cx, recto. Y ahora hago sub str endp. Bien.

Una vez que hice esto, yo acá hice una compilación bastante directa. Después pueden ver algún detallecito y mejorarlo un poco. Por ejemplo, yo usé acá cx para respaldar pos. Y en realidad el resultado lo tengo que retornar en AX. Así que si me doy cuenta de eso, ¿qué es lo que dice acá? Tuve que cargar el valor que tenía respaldado en AX para poder retornar. Porque la letra me dice que lo retorne en AX. Y en realidad yo AX no lo usé en ningún otro lado. Así que acá yo puedo agarrar y en vez de respaldar a pos en CX, lo respaldo en AX directo. Y entonces acá sí tengo que poner ax, pero acá esta instrucción me la puedo evitar.

Porque ya está en ax el valor de pos. Porque era donde lo había respaldado. De ahí me ahorré esa instrucción. Bien. Bueno, entonces nos queda la parte c. que nos dice discutir si podría aumentarse la velocidad del algoritmo en assembler en caso de que se conocieran los largos de ambos strings. Esta pregunta depende mucho de cuál es el algoritmo que yo haya usado. Para este algoritmo que yo usé se me ocurre que podemos mejorar un poquito el algoritmo en vez de buscar desde acá hasta que llego al nulo en realidad basta con que corte la búsqueda cuando el índice está quedan menos caracteres digamos para recorrer acá del largo buscado porque eso quiere decir de que no lo voy a encontrar o sea que podría optimizarlo un poquito si yo conociera el largo del texto y el largo de buscado para cambiar esta condición para que pos tiene que ser menor que el largo del texto menos el largo buscado.

Podría tomar esa pequeña optimización que funcionaría para el caso en el que el texto buscado no está, corto antes la búsqueda.
