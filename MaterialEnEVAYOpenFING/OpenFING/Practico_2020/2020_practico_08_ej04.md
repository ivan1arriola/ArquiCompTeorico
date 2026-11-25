---
id: "T07_2020_practico_08_ej04"
curso: "Arquitectura de Computadoras"
categoria: "por_tema"
tema_codigo: "T07"
tema: "Microprocesador 8086 y ensamblador"
tipo: "practico_2020"
anio: 2020
numero: 13
titulo: "Práctico 8, ejercicio 4 — Recursión 8086 (árbol binario)"
anuncio_docente_2020: "Práctico 9, ejercicio 4"
duracion: "00:41:05"
fragmentos: 9
subtitulos: 559
palabras: 4222
fuente_vtt: "OpenFING/Practico_2020/vtt_originales/2020_practico_08_ej04.vtt"
archivo_jsonl: "OpenFING/Practico_2020/2020_practico_08_ej04_fragmentos.jsonl"
---

# Práctico 8, ejercicio 4 — Recursión 8086 (árbol binario) (OpenFING 2020)

- **Tema:** T07 — Microprocesador 8086 y ensamblador
- **Tipo:** Clase práctica (2020) | **Año:** 2020 | **Duración:** `00:41:05` | **Fragmentos:** 9 | **Palabras:** 4222
- **VTT original:** `OpenFING/Practico_2020/vtt_originales/2020_practico_08_ej04.vtt` | **JSONL RAG:** `OpenFING/Practico_2020/2020_practico_08_ej04_fragmentos.jsonl`

> **Ejercicio:** numeración de la letra 2023 (Práctico 8, ejercicio 4). En el video el docente lo anuncia como "Práctico 9, ejercicio 4" (numeración del curso 2020). Ver [`README_ejercicios.md`](README_ejercicios.md).


> **Nota para agentes de IA:** Transcripción automática depurada en párrafos sin invención ni corrección académica del texto hablado. Contrastar términos técnicos contra `02_Apuntes_Teoricos/` y citar `id` + marca temporal.

## Índice de bloques (5 min)

| Bloque | Rango | Palabras | Inicio texto |
|---:|---|---:|---|
| `p001` | `00:00:00 – 00:04:54` | 465 | Buenos días. Hoy vamos a ver el ejercicio 4 del práctico 9, que es lo sigui... |
| `p002` | `00:05:02 – 00:10:03` | 623 | Y lo que dije del algoritmo es que una vez que calculo la profundidad de la... |
| `p003` | `00:10:03 – 00:15:05` | 468 | cualquier lugar de la memoria. No están confinados a un segmento en particu... |
| `p004` | `00:15:06 – 00:20:06` | 570 | Entonces hago mov BP o sea cargo el contenido del stack pointer en el base ... |
| `p005` | `00:20:07 – 00:25:05` | 442 | OR modifica las flags, pero MOV no modifica las flags. Así que este salto c... |
| `p006` | `00:25:08 – 00:30:10` | 501 | de árbol derecho. Bien, ahora puedo comparar BX con AX y eso está ahí compa... |
| `p007` | `00:30:10 – 00:35:14` | 531 | Entonces tengo que verificar ahora qué registros usé. Y en esta rutina, bue... |
| `p008` | `00:35:14 – 00:40:16` | 517 | mi programa y voy a suponer que estoy en un paso base. Así que hago estos t... |
| `p009` | `00:40:17 – 00:41:05` | 105 | n más 1. me dio 14 por n más 1 porque mi programa tiene un paso base que es... |

---
## 00:00:00 – 00:04:54

Buenos días. Hoy vamos a ver el ejercicio 4 del práctico 9, que es lo siguiente. Se considera un árbol binario cuyo nodo es definido de la siguiente manera. Es una estructura de nodo que tiene un puntero a nodo izquierdo, un puntero a nodo derecho y un short con el número. donde izquierdo y derecho son los punteros a los dos subárboles del nodo. El árbol no tiene por qué estar balanceado. El valor nul en cualquiera de los nodos izquierdo o derecho indica que el nodo no tiene un sucesor por la correspondiente rama del árbol. Entonces, por ejemplo, en este ejemplito Si este es el nodo raíz, el nodo derecho tendría el valor nulo porque no hay.

El nodo izquierdo apuntaría a este nodo. Ahora parado en este nodo, el nodo izquierdo apunta a este. Y en este nodo, tanto el nodo izquierdo como el derecho, ambos apuntan a nulo. Y así sucesivamente. La parte A. Nos pide lo siguiente. Escribir en un lenguaje de alto nivel una función recursiva que calcula la profundidad del árbol. La profundidad del árbol es el largo máximo de caminos entre la raíz y el nodo. O sea, un árbol que solo tiene una raíz tiene una profundidad cero.

Un árbol que tiene dos niveles, como si fuera hasta acá cortado, tendría profundidad 1. Uno que tiene tres niveles tendría 3. Y este ejemplito tendría 2. Y este tendría 0 estar acá. 1, 2, 3. O sea que la profundidad de este ejemplito sería 3. ¿Bien? Bueno, así que la parte A nos pide eso. Así que me puedo definir una variable profundidad que me va a calcular donde voy a mantener la profundidad que haya calculado.

Fíjense que el algoritmo lo que tengo que hacer básicamente es fijarme si estoy en un nodo válido, calcular la profundidad del nodo izquierdo, de la subrama izquierda y calcular la profundidad de la subrama derecha, tomar la mayor de las dos y a eso sumarle uno y ahí tendría la profundidad del árbol. Ese sería el algoritmo que voy a tratar de implementar. Entonces, para esta implementación voy a preguntar si el nodo en el cual estoy parado es nulo. Y si es nulo, voy a retornar como que fuera una profundidad menos uno. Y si no, voy a ir calculando recursivamente las profundidades. Así que voy a preguntar if árbol es igual... Bueno, en realidad sí es distinto de nulo...

Si es distinto de nulo puedo asignar a esta variable prof la profundidad del nodo izquierdo de árbol en la rama izquierda. Puedo calcular la profundidad de la rama derecha árbol derecha Y si la profundidad derecha es mayor que la profundidad izquierda, que la tengo cargada en prof, en ese caso prof es igual a derecha.

## 00:05:02 – 00:10:03

Y lo que dije del algoritmo es que una vez que calculo la profundidad de las dos subramas me quedo con el mayor y a eso le voy a sumar uno. Así que prof más más. Y eso es lo que retornaría. Si el árbol es nulo le doy un valor que me va a convenir. Que es darle el valor menos uno. y acá returnProf. Entonces veamos primero con este ejemplito a ver si este algoritmo está haciendo lo que yo quiero. Con este ejemplito que puse acá. Llama a la rutina pasándole la raíz.

La raíz no es nula. Entonces entro por aquí, llama por la rama izquierda, Entro en la recursión, estoy otra vez ahora acá parado, no es nulo, llamo por la rama izquierda. Entro en la recursión, no es nulo, llamo por la rama izquierda, que es nulo, por lo tanto devuelve menos 1. Así que prof queda en esta llamada, prof queda con menos 1. Ahora llamo para la rama derecha que también es nulo, por lo tanto devuelve menos 1.

Le suma 1 porque hace prof++, así que menos 1 más 1 me queda en 0, retorno 0. Así que acá calculo como que por acá viene con 0. sube de la recursión y prof en este punto de la recursión está con cero pero tiene que irse por esta rama así que va por la rama derecha a calcular la profundidad cuando llega en la rama derecha no es nulo va por la izquierda que si es nula así que acá le devuelve menos uno Va por la derecha, que no es nula, así que intenta nuevamente. Va por la izquierda, le da menos 1. Va por la derecha y le da también menos 1. Así que se queda con menos 1, pero le suma 1 más 1, así que prof de este le da 0 también.

retorna cero así que DER en esta llamada quedó con cero cero es mayor que menos uno así que PROF es igual a DER así que PROF queda con cero pero como hace PROF más más PROF queda con uno o sea que acá profundidad calculó como que tenía profundidad uno lo cual es cierto visto desde este punto como una raíz la profundidad acá es uno va para arriba queda DER Con 1, DER es mayor que PROF, así que PROF es igual a DER, así que PROF queda con 1. Pero como le suma 1, PROF queda con 2. En este punto, ahora sube para acá y queda prof igual a 2. Me falta calcular la rama derecha. Cuando va por la rama derecha está nulo, así que le devuelve menos 1.

Así que esta va prof con 2, hace prof más más y le queda 3, que es el valor de la profundidad. Bien, así que el algoritmo parecería que está funcionando bien. Ahora, por lo menos en este ejemplito, probamos que anduvo bien. Vamos a pasar a la parte B. La parte B dice lo siguiente. Compilar la rutina en a Selmer de 8086. El programa llamador hace la siguiente invocación. Puyea el segmento del árbol. Puyea el desplazamiento del árbol. Esto está puesto entre comillas porque constantes no se pueden puyear. Pero vamos a suponer que de alguna manera se puyea el segmento y el desplazamiento.

Se llama profundidad. Y luego se retira el parámetro de resultado del stack. O sea que el resultado se devuelve en el stack y los argumentos se deben retirar del stack. Se deben conservar todos los registros. Bien, entonces el primer detalle que en el alto nivel no lo vemos, pero ahora cuando empezamos a compilar lo estamos viendo, es que los nodos estos pueden estar en

## 00:10:03 – 00:15:05

cualquier lugar de la memoria. No están confinados a un segmento en particular. Por lo tanto, un puntero a uno de estos nodos requiere dos palabras, 4 bytes. Dos bytes para el segmento y dos bytes para el desplazamiento. O sea que en el bajo nivel, este puntero a nodo izquierdo se compone de un offset y de un segmento. Y lo mismo este nodo. Así que en la estructura de memoria para un nodo, esta es la memoria y por acá están las direcciones altas y por acá las direcciones bajas.

Si tengo un nodo por acá, lo primero que va a estar es el desplazamiento del subnodo izquierdo. luego va el segmento izquierdo luego va el desplazamiento derecho y luego va el segmento derecho y recién después va el dato y todo esto es un nodo ¿Bien? Así que yo voy a tomar esta convención que en memoria el nodo va primero el desplazamiento del nodo izquierdo, luego el segmento, desplazamiento del nodo derecho, segmento del nodo derecho y recién después va el número que no lo voy a usar en este problema.

Y bueno, lo otro importante para esta rutina, profundidad... es que me piden que mantenga todos los... conservar todos los registros. Entonces no puedo sobrescribir ningún registro sin antes respaldarlo en algún lugar. Y como es una rutina recursiva, el lugar más adecuado para respaldar los registros que estoy trabajando es el stack. Bien. Y entonces para eso voy a usar BP. para poder pinchar una ubicación del stack y a partir de ahí poder acceder a los datos que están en el stack, a los parámetros que quiero. Entonces, de vuelta, si yo tengo acá mi mapita de memoria, con las direcciones altas por acá, las direcciones bajas por acá, por algún lugar está el stack, por acá vamos a suponer, Cuando me llaman colocan primero el segmento.

Luego hacen push del desplazamiento. Y luego hacen el call. Así que por acá queda la dirección de retorno. Bien, entonces la gracia es usar BP que con él yo puedo pinchar una ubicación del stack y acceder a los parámetros sin perder el valor de los registros porque los voy a respaldar. Entonces, lo que hacemos, lo primero que tenemos que hacer para poder preservar todo y de todas maneras poder acceder a estos datos, es preservar justamente BP, que lo voy a modificar.

Así que hago push BP. Así que por acá. Pusheo a BP. En ese momento, el stack pointer... está apuntando a el contenido de BP. ¿Sí? Que no me interesa cuál es. Yo lo guardé acá para preservarlo. Lo que quiero hacer ahora es sobreescribir BP para, justamente, quiero que BP quede pinchado en este lugar del stack.

Así tengo un lugar conocido de donde puedo tener los datos.

## 00:15:06 – 00:20:06

Entonces hago mov BP o sea cargo el contenido del stack pointer en el base pointer y ahora primero lo había respaldado y ahora lo sobre escribo con el valor de SP entonces ahora yo sé que si accedo a la posición de memoria apuntada por BP el stack segment apuntando al desplazamiento BP, eso me da el contenido del viejo BP. Si lo hago BP más 2, me da la dirección de retorno. El contenido es la dirección de retorno. BP más 4 es el desplazamiento del árbol y BP más 6 es el segmento. Entonces ahora, por acá dejo un espacio para...

hacer todos los push que vaya requiriendo hacer. O sea, cada vez que modifica algún registro, antes tengo que asegurarme de haberlo guardado en el stack para poder recuperarlo y que no se sobrescriban los registros, que es lo que me pide la letra. Así que por acá dejo eso y vamos viendo, dependiendo de cuál es uso, cuáles voy agregando. A medida que vaya usando registros, voy a ir haciendo push acá. bien entonces puedo ir cargando lo primero que hacer es ver si árbol no es nulo y árbol me lo pasaron por parámetro así que en BP más 4 está el desplazamiento y BP más 6 está el segmento cargo En uno de los registros que después puedo direccionar a memoria, como BP ya lo estoy usando para direccionar al stack, el otro base que me sirve en general usar va a ser BX.

Así que en BX cargo el contenido de BP más 4. Así que BX tiene el desplazamiento del árbol, del nodo donde estoy parado. Ahora tendría que cargar el segmento. Entonces por ahora lo voy a cargar a un registro temporal a X. Ahí voy a cargar el contenido de BP más 6, que es el segmento. y lo cargo en AX, porque yo tengo que preguntar si el árbol no es nulo, porque si es nulo tengo que poner profundidad menos 1 y retornar. Ahora, nulo en este caso, como cada nodo tengo que darle segmento y desplazamiento, nulo es que tanto El desplazamiento como el segmento que me pasaron sean los dos nulos.

Los dos tienen que valer cero para que yo considere que el nodo es nulo. Entonces eso, por ejemplo, lo puedo hacer con un OR. Voy a cargar primero el... Ya lo cargo para tenerlo. MOVDS... con AX, así que en DS voy a usarlo para poder direccionar el árbol. Es el segmento del árbol. Así que por ahora voy usando AX, BX y DS. Esos los tendría que pushear acá. Entonces ahora si quiero saber que tanto AX como BX sean los dos nulos puedo hacer un OR por AX, BX y esto me va a prender la flag de Z si los dos son nulos.

Bien? Si los dos valen cero. Así que lo que puedo hacer es hacer por acá un SHAMP Z al fin Que el fin lo que va a hacer es recuperar, guardar todo el resultado final, el "-1", ponerlo en el stack, recuperar todo el contexto y terminar. Ahora, ¿cómo sé cuál va a ser el "-1"? Porque le voy a cargar el valor, voy a decir que en AX voy a ir guardando la profundidad. O sea que shortProf va a ser AX. Entonces puedo poner acá, mod AX, "-1". Y es importante acá notar que

## 00:20:07 – 00:25:05

OR modifica las flags, pero MOV no modifica las flags. Así que este salto condicional en realidad está testeando la condición que se calculó en este OR. O sea que va a saltar a fin si tanto AX como BX en este momento valían los dos cero. Y no importa que yo acá en el medio haya cargado AX con menos uno. ¿Bien? Bueno, si no estoy ahí, en el fin, o sea que esto básicamente compiló. Si el árbol es nulo, prof vale menos uno. AX es igual a prof. Y el fin es algo que tengo que escribir al final. Si no, tengo que hacer la primera llamada recursiva.

La primera llamada recursiva tiene que llamar a profundidad del nodo izquierdo del árbol. Y la forma de llamar es la que habíamos visto acá. Primero tengo que pujar el segmento, luego el desplazamiento y después llamar a profundidad. Así que yo ya tengo ahora en DS2.bx el comienzo del nodo. Acá. Del nodo donde estoy parado.

así que si tengo que pushear primero el segmento de izquierdo sería push de bx más 2 o sea voy al contenido apuntado por DS dos puntos BX más dos eso me da el segmento del sub árbol izquierdo y eso es lo que pusheo y lo mando al stack y ahora pusheo el desplazamiento push BX y hago la llamada recursiva col profundidad A la vuelta de esa llamada recursiva, en el stack voy a tener el resultado de la profundidad del subárbol izquierdo.

Y mi código lo que desee es dejarlo en la variable prof. Y yo comenté por acá arriba que voy a usar ax para prof. Así que hago pop ax. Y ahora, entonces, esto ax es igual a... y profundidad árbol izquierdo. Profundidad de árbol izquierdo. Ahora tengo que hacer la llamada, la segunda llamada recursiva, la que va por el subárbol derecho, que es muy parecido a esto, solo que ahora tengo que apuntar acá y acá, perdón, pushear el segmento y el desplazamiento del nodo derecho. Así que hago push bx más 6 porque DS2.bx es acá, DS2.bx más 2 era el segmento, más 4 es el desplazamiento derecho, más 6 es el segmento derecho.

Así que puyeo el segmento derecho, puyeo el desplazamiento derecho y hago la segunda llamada recursiva. con profundidad. Ahora el programa sigue por acá. A la vuelta de la segunda llamada recursiva tengo que cargarlo en una variable derecha. Y ya no voy a usar más el nodo donde estaba parado, así que puedo usar BX para eso. Así que puedo hacer POP BX.

Y esto es BX es igual a profundidad

## 00:25:08 – 00:30:10

de árbol derecho. Bien, ahora puedo comparar BX con AX y eso está ahí comparando derecho con profundidad, con izquierdo. Y si es menor o igual, less or equal JLE a ELSE. Y acá, si no, es porque tengo que cargar profundidad, que lo tengo en AX, con el valor que tiene derecho, que es BX. Así que MOV AX, BX. Acá tendría ELSE. Pero en realidad...

Ahora acá, en esta etiqueta ELSE... tanto se tome como no se tome, tengo que sumarle uno a profundidad, o sea, INC a X. Y esto está compilando la parte que dice PROF más más. ¿Bien? Así que ahora tendría que retornar PROF. Tanto el paso base, que es este, que pone prof en ax con el valor menos 1 va a fin como el paso recursivo que una vez que termina la recursión tiene en ax prof es lo que tengo que ahora que poner en el stack así que acá viene fin entonces ahora volvemos a ver cuántos parámetros me pasaron cuando me llamaron y cuántos tengo que devolver, porque me piden que retire los parámetros del stack, pero que guarde el resultado también en el stack.

A mí me pasaron dos parámetros por stack, el segmento y el desplazamiento. Y cuando retorno voy a devolver un único parámetro, que es la profundidad. O sea que lo que yo quiero que ocurra es que acá quede la profundidad que acá quede la dirección de retorno y que el stack pointer quede acá para que cuando haga ret se retorne de la llamada recursiva y quede solamente en el stack la profundidad. Bien. Entonces para hacer eso Lo que tengo que hacer primero es colocar el resultado acá.

Que es donde estaba el segmento tengo que poner la profundidad. El segmento estaba en BP más 6 y la profundidad la tengo en AX. Así que si yo pongo MOV BP más 6 coma AX estoy... poniendo a la profundidad el resultado en el stack, en el lugar correcto del stack. Ahora lo que tengo que hacer es mover la dirección de retorno. La dirección de retorno, que está acá, la quiero llevar, está en BP más 2, la quiero llevar a BP más 4. Entonces para eso uso dos instrucciones. MOV AX, coma, bp más 4 con eso en ax tengo la dirección de retorno ax es igual a dir ret y ahora muevo eso perdón, bp más 2 muevo ax, bp más 2 carga la dirección de retorno que está en bp más 2 y la ponen ax Y esto lo guardo en BP más 4.

O sea, donde estaba el desplazamiento, que ya no lo preciso, voy a poner la dirección de retorno. Entonces voy a poner acá BP más 4 coma AX. Bien. Y ahora, ya casi casi que terminé. Me falta acomodar el stack. y toda la parte del contexto, que todavía no lo guardé, dije que acá dejaba el espacio y que lo tendría que recuperar al final.

## 00:30:10 – 00:35:14

Entonces tengo que verificar ahora qué registros usé. Y en esta rutina, bueno, usé BP, pero que ya lo pushé acá al principio. Después usé BX, AX y DS. Y ninguno más. Después siempre usé los mismos. Así que, push AX, push bx push bs son los tres registros que modifique así que completando esto cuando yo entraba en la rutina después de pushear bp al final lo que terminé haciendo fue respaldando ax respaldando bx y respaldando bs Y el stack pointer está acá.

Así que lo que hago ahora es ir para atrás. Empiezo a recuperar el contexto que fui respaldando. Así que hago pop ds y ahora el stack pointer apunta acá. pop bx y ahora el stack pointer apunta acá. pop ax y ahora el stack pointer apunta acá pop bp y ahí recuperé todo el contexto que había modificado y ahora el stack pointer me quedó apuntando acá pero lo que yo quería al final no era que me quede apuntando ahí sino que me quede apuntando acá entonces para eso Simplemente hago ADD SP,2, le sumo dos lugares al SP, que estaba acá, y lo dejo apuntando arriba.

Y ahora sí, SP está apuntando a la dirección de retorno, que era lo que quería. Así que estoy en condiciones de hacer RET y terminar. Y lo único que dejo en el stack es la profundidad que calculé. Así que acá termino el programa poniendo... profundidad en P. Bien. Y con esto terminé de compilar esta rutina. Ahora vamos a la parte C, que dice lo siguiente. Calcular el tamaño del stack necesario en el peor caso para un árbol con N nodos. Bien. Entonces, Para calcular el consumo de stack de las rutinas recursivas tengo que hacer dos cosas.

Tengo que, primero, saber cómo es la topología, en este caso del árbol, que hace que consuma más stack este programa. Y después calcular cuánto consumo en cada paso recursivo y cuánto consumo en el paso base. Sobre la topología, en este caso, no nos piden demostrarlo, pero se ve que si yo tengo n nodos, En realidad a mí voy a tener más recursiones si siempre tengo un solo hijo en cada uno de los nodos. O sea, este arbolito que tengo acá no sería un peor caso para 1, 2, 3, 4, 5 nodos. Un peor caso para 5 nodos sería algo que siempre tiene...

un solo hijo en cada uno de los nodos. Uno, dos, tres, cuatro, cinco. O sea que generan una lista. Puede ser una lista por izquierda, una lista por derecha o una lista que va y viene en este caso porque por cómo hice el ejercicio no depende en este caso del camino que tome. Lo que sí depende es de cuántas recursiones hago entonces que generen una lista. Para calcular el paso base Lo que tengo que hacer es suponer que justamente estoy en el caso donde el nodo era nulo, que era el paso base, y calcular cuánto consumo de stack tengo.

Entonces, tengo... que pusheo el segmento del árbol, que pusheo el desplazamiento, tengo la dirección de retorno porque guardo la profundidad y empiezo a correr

## 00:35:14 – 00:40:16

mi programa y voy a suponer que estoy en un paso base. Así que hago estos tres push, AX, BX y DS. BP, AX, BX y DS. Así que pusheo BP, AX, BX y DS. Hago estas operaciones y cuando hago este OR los dos eran nulos, BX y AX eran nulos, por lo tanto estoy en el paso base y salto a fin. Acá no consumo más stack, acá a fin, simplemente acomodo y recupero. Por lo tanto, el consumo del paso base son 4 bytes por los dos parámetros que se pasan, así que vamos a poner acá paso base 4 bytes de parámetros 2 bytes de la dirección de retorno y 2, 4, 6, 8 8 bytes de contexto.

Ese es el consumo del paso base. Así que son 10, 14 bytes. Cuando estoy en el paso recursivo, voy a tener, paso recursivo, Tengo dos pasos recursivos. Cuando voy por la izquierda y por la derecha. Debería calcular los dos y quedarme con el peor caso. Pero en realidad los dos, por cómo lo programé, los dos van a consumir lo mismo. Porque lo que hago, desde que estoy acá hasta acá, no guardé nada más en el stack. Entonces, cuando voy a arrancar el paso recursivo por la izquierda, el contexto que guardo es el segmento del subárbol izquierdo.

El desplazamiento del subárbol izquierdo son 4 bytes de parámetros hago el call que es la dirección de retorno y los parámetros que tenía el contexto que había guardado que es el mismo que tenía para el paso base porque para llegar a este punto lo único que guardé fue bp ax dx y ds así que de vuelta en el paso recursivo para este caso para el primer call tengo 4 bytes de parámetros 2 bytes de dirección de retorno y 8 bytes de contexto. Cuando vuelvo de la recursión por la izquierda, Había un dato que quedó, pero como devuelve menos, o sea, está consumiendo, cuando volví, está consumiendo menos stack de que consumía cuando se hizo la llamada, porque hay un parámetro, o sea, pasé dos parámetros y me devuelve un solo resultado, que además lo quito del stack.

Así que cuando voy a la segunda llamada recursiva, no agregué nada más en el stack. porque estos dos push corresponden a los parámetros de la llamada recursiva para el subárbol derecho. Así que la recursión del subárbol derecho también consume 4 bytes de parámetros, 2 bytes de la dirección de retorno y los 8 bytes de contexto que había preservado para llegar ahí. Por lo tanto, tengo de vuelta el mismo caso. Y esto me da 14 bytes. No es que tengo que sumar los 14 y los 14 de cada rama, porque lo que tengo que hacer es quedarme con el peor caso.

El peor caso es que vaya por la izquierda o por la derecha en cada recursión. No importa por cuál tome. Entonces, el consumo de stack para n nodos termina siendo de 14 bytes multiplicado por... n pasos recursivos más un paso base, o sea 14 por

## 00:40:17 – 00:41:05

n más 1. me dio 14 por n más 1 porque mi programa tiene un paso base que es cuando se mete y el nodo es nulo. Si hubiesen hecho una implementación distinta en la cual primero preguntan por si el nodo al cual quiero ir existe o no para recién ahí llamarlo, ahí les daría un poquito distinto el cálculo del stack. Bien, pero en este programa que hicimos nosotros Estamos consumiendo 14 bytes, tanto para cada paso recursivo como para el paso base que es extra, que es para cuando la llamada se hace con nulo en los parámetros de segmento y desplazamiento.
