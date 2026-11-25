---
id: "T06_2020_practico_06_ej01"
curso: "Arquitectura de Computadoras"
categoria: "por_tema"
tema_codigo: "T06"
tema: "Máquina lógica general, Von Neumann, CPU e instrucciones"
tipo: "practico_2020"
anio: 2020
numero: 8
titulo: "Práctico 6, ejercicio 1 — Formato de instrucciones (RISC 16 bits)"
anuncio_docente_2020: "Práctico 6, ejercicio 1"
duracion: "01:17:21"
fragmentos: 16
subtitulos: 1309
palabras: 10301
fuente_vtt: "OpenFING/Practico_2020/vtt_originales/2020_practico_06_ej01.vtt"
archivo_jsonl: "OpenFING/Practico_2020/2020_practico_06_ej01_fragmentos.jsonl"
---

# Práctico 6, ejercicio 1 — Formato de instrucciones (RISC 16 bits) (OpenFING 2020)

- **Tema:** T06 — Máquina lógica general, Von Neumann, CPU e instrucciones
- **Tipo:** Clase práctica (2020) | **Año:** 2020 | **Duración:** `01:17:21` | **Fragmentos:** 16 | **Palabras:** 10301
- **VTT original:** `OpenFING/Practico_2020/vtt_originales/2020_practico_06_ej01.vtt` | **JSONL RAG:** `OpenFING/Practico_2020/2020_practico_06_ej01_fragmentos.jsonl`

> **Ejercicio:** numeración de la letra 2023 (Práctico 6, ejercicio 1). En el video el docente lo anuncia como "Práctico 6, ejercicio 1" (numeración del curso 2020). Ver [`README_ejercicios.md`](README_ejercicios.md).


> **Nota para agentes de IA:** Transcripción automática depurada en párrafos sin invención ni corrección académica del texto hablado. Contrastar términos técnicos contra `02_Apuntes_Teoricos/` y citar `id` + marca temporal.

## Índice de bloques (5 min)

| Bloque | Rango | Palabras | Inicio texto |
|---:|---|---:|---|
| `p001` | `00:00:00 – 00:05:01` | 781 | Bueno, ¿qué tal? Soy Federico Rivero. Hoy vamos a trabajar en el práctico 6... |
| `p002` | `00:05:01 – 00:09:57` | 807 | registros. Voy a hacer un paréntesis ya porque hay una de las preguntas teó... |
| `p003` | `00:10:02 – 00:15:06` | 665 | y not. Y va a empezar con un opcode de 4 bits. Luego el registro 1. Y luego... |
| `p004` | `00:15:06 – 00:20:07` | 591 | voy a poner primero el registro 1 acá Y luego el inmediato de 8 bits en el ... |
| `p005` | `00:20:07 – 00:25:09` | 685 | mantener cierta coherencia en general como los registros de la cpu son de 1... |
| `p006` | `00:25:09 – 00:30:11` | 659 | direcciones 0xabcd y las siguientes 0xabce. Lo que estoy asumiendo es que c... |
| `p007` | `00:30:12 – 00:35:12` | 652 | Voy a verlo menos ahora. ¿Por qué dije eso? Porque si... ¿Cómo es? F00. Si ... |
| `p008` | `00:35:16 – 00:40:16` | 626 | En un cierto registro. Luego haríamos un shift left de esto hacia la izquie... |
| `p009` | `00:40:18 – 00:45:17` | 634 | El shift left te deja ceros en la parte menos significativa. O mejor dicho,... |
| `p010` | `00:45:18 – 00:50:19` | 712 | con, vayan a la cartilla cuando estén en load del server, porque tienen for... |
| `p011` | `00:50:20 – 00:55:21` | 713 | Al hacer la resta, ¿no? Esto se parece bastante a lo que precisamos acá. O ... |
| `p012` | `00:55:21 – 01:00:20` | 628 | Voy a El MOBI, si se acuerdan, empezaba con un byte que tenía el opcode y l... |
| `p013` | `01:00:23 – 01:05:22` | 657 | si dir menor que fin, vamos a poner salto, Seteo la bandera carry C. Vamos ... |
| `p014` | `01:05:24 – 01:10:24` | 715 | Ah, la iniciación de las variables. Bien. Es otro bloque conceptual distint... |
| `p015` | `01:10:24 – 01:15:19` | 500 | subcontrato. Dicen, dado lo que está acá, yo pongo el binario que dice el f... |
| `p016` | `01:15:25 – 01:17:21` | 276 | ¿Cómo ven la parte de acá? Está trivial. Simplemente saber que entienden có... |

---
## 00:00:00 – 00:05:01

Bueno, ¿qué tal? Soy Federico Rivero. Hoy vamos a trabajar en el práctico 6 de arquitectura de computadoras, que trata sobre formato de instrucción y manejo de instrucciones y arquitectura con Neumann. El ejercicio a resolver es el ejercicio 1. Copié un pedacito de la letra, pero obviamente lean la letra primero antes de poder saber el video. Nos presenta mi procesador RISC de 16 bits con 16 registros. Está anunciado acá arriba. Y nos dan un set de instrucciones que implementa esa CPU. Y la idea es trabajar con esas instrucciones para resolver algún programa y luego compilarlo.

Las instrucciones las escribí acá, pero voy a explicar un poquito qué hace cada una porque en la letra tiene una descripción. La instrucción NOP no realiza ninguna operación. La instrucción MOBI recibe un inmediato y un registro. y guarda el inmediato en los bits menos significativos del registro 1. Este inmediato es de 8 bits, como está aclarado en la letra. La instrucción moveR toma el contenido del registro 1 y lo guarda en el registro 2. La instrucción load carga el contenido de memoria apuntado por registro 1 en el registro 2. La instrucción save guarda el registro 1, o sea, el contenido del registro 1, en la dirección apuntada por el registro 2.

Luego vienen una serie de operaciones aritmético-lógicas que todas tienen un formato de tres registros, donde los primeros dos son el origen y el tercero es el registro de destino. Esto ya les da una pista de que la arquitectura es una arquitectura de tres vías, porque se utilizan tres registros para algunas de sus operaciones. Bueno, ADD y SUB son suma y resta. No está explicitado, pero son en complemento a 2, se sobreentiende. Suma registro 1, registro 2 y guardan registro 3. Resta registro 1, registro 2 y lo guardan registro 3. Luego está shift left y shift right, que toman registro 1 y lo corren hacia izquierda o derecha tantos bits como diga registro 2 y lo guardan registro 3.

AND, OR, XOR son las operaciones clásicas lógicas bit a bit. Luego tenemos el NOT, que toma el contenido del registro 1, lo niega bit a bit y lo guarda en el registro 2. Y finalmente unas operaciones de salto. Salto incondicional, que toma la dirección apuntada por registro 1 y salta a esa dirección. Y jump carry y jump zeta, que lo que hacen es saltar hacia la dirección apuntada por registro 1. Si las banderas carry y z valen 1 respectivamente. Estos son saltos condicionales que, como vamos a ver, se utilizan para implementar ifs, whiles y otro tipo de saltos condicionales.

Bueno, algunas cosas más que dice la letra. Las flags z y carry son afectadas por las operaciones aritmético-lógicas. Eso es normal en las arquitecturas. Es decir, cuando se ejecuta un add, un sub, un XOR, un NOT y cualquiera entre medio, al final del cálculo se actualizan las banderas z y carry. Típicamente ustedes ya saben que las arquitecturas dan otros bits de condición, otras flags. Esta es bastante reducida y parte de la dificultad del ejercicio que vamos a ver más adelante es, bueno, cómo implementar ciertas condiciones con lo limitado del set de registros. Eso es algo que aparece bastante a lo largo del práctico.

Les vamos a dar set de instrucciones que no son tan poderosos como los que vamos a ver a final del curso, como en 8086. Y la gracia es que pueden resolver los ejercicios con lo que tienen. La parte del programa lo voy a explicar después en la parte B y C, que son de inscribir un programa. La parte A dice, define un formato de instrucción para la CPU e indique el largo de instrucción. Podemos empezar por la parte, por lo último que dice, indique el largo de instrucción. Ustedes ya saben que cuando la arquitectura es RISC, Creo que no lo escribí en el pizarrón, pero dice conseguir un microprocesador RISC de 16 bits.

Cuando la arquitectura es RISC, todas las instrucciones tienen el mismo largo. Y típicamente coinciden con el largo del registro. Por lo menos en los ejercicios que ponemos nosotros, coincide con el largo del registro, coincide con el ancho de la arquitectura. ¿Por qué? Para que durante el inicio del ciclo de instrucción, cuando se busque una instrucción desde memoria, baste con hacer una transferencia de bus, o sea, una palabra de memoria, y eso ya contenga la instrucción. Con eso se simplifica mucho la construcción del CPU porque el Instruction Register puede ser de 16 bits. Todo lo que es el camino de datos puede mantenerse en 16 bits, así como los

## 00:05:01 – 00:09:57

registros. Voy a hacer un paréntesis ya porque hay una de las preguntas teóricas del inicio del práctico que dice, ¿qué implica decir que una arquitectura es de n bits? Los tamaños de cuáles recursos de hardware quedan determinados. Y bueno, eso es lo que estaba comentando en medio de ahora. Ya lo contesté a la pasada. Típicamente, si una arquitectura es de N bits, los registros tienen N bits. El registro de instrucción tiene N bits. La ALU opera con palabras de memoria, con datos de 16 bits, de N bits, perdón. Y el camino de datos es de N bits. Todo esto vuelve a la parte A, que decía define un formato de instrucción para el CPU e indique el largo de instrucción.

El largo de instrucción ya dijimos que es de 16 bits en este caso, por lo que la arquitectura es RISC. Vamos a definir los formatos. La idea es... ¿Qué es lo que estamos tratando de hacer? Codificar toda esta información de las instrucciones para que la CPU, una vez que toma una palabra de memoria con una instrucción, sepa qué es lo que tiene que hacer. O sea que la CPU tiene que leer una cadena de bits de 16 bits y lograr discernir si es un sub, que voy a hacer una resta de registros, o un jump carry, o un knob. Para eso lo que hay que hacer es definir formatos. Vamos a poner un ejemplo y mientras lo escribo lo voy explicando.

Le voy a poner un formato NOP. Le voy a decir OK. Mi instrucción NOP se va a representar de esta manera. Hago una tira de 16 bits. Un byte de un lado y un byte del otro. Y digo OK. Sí. Porque está explicado en teórico que lo primero que va a hacer la CPU cuando cargue una instrucción desde memoria es fijarse en el código de operación. Es decir, típicamente los primeros bits de una instrucción se designan para identificar qué instrucción es. ¿Cómo puedo identificar qué instrucción es?

Le asigno un código binario a cada tipo de instrucción y con eso la CPU va a poder decir, ok, bueno, estoy leyendo un sub o estoy leyendo un jumpset. ¿Qué se necesita para poder determinar eso? Hay que saber, dada la cantidad de instrucciones, en este caso, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16. Dado que son 16 instrucciones, se precisan 4 bits para identificarlas. Algo importante que es que para que el opcode sea útil y la CPU pueda decodificar de qué instrucción estamos hablando, el opcode tiene que estar siempre en esa posición para todas las instrucciones.

¿Por qué? Porque cuando yo cargo desde memoria una instrucción, no tengo ni idea de con qué estoy trabajando. O sea, que tengo que ir siempre a una sección fija a ver con qué instrucción es. Entonces, volviendo al formato NOP. Si yo tengo una instrucción de 16 bits y con 4 bits yo ya determino que es un NOP, qué hago con los 0x12? acá me están sobrando 4 del primer byte y 8 del segundo byte bueno típicamente lo que hace es dejarse en 0 porque como no se van a usar le vamos a poner algún valor que podría ser otro podríamos ponerle 1 si quisieramos pero lo típicamente lo que hacemos típicamente es poner 0 está bien con esto estoy diciendo ¿Qué?

Escribe un formato de instrucción, le estoy llamando formato NOP. ¿Por qué? Porque la instrucción que la usa es el NOP. Voy a escribir formato, nombre de formato, dos puntos, las instrucciones que la usan. Como es solo el NOP, le pongo formato. Luego, si miramos el resto de las instrucciones, vamos a ver que ninguno tiene esta forma. Ninguno es solo el código de operación. Todos los demás tienen operandos. Entonces, para poder codificar los operandos, hay que usar un formato diferente. Vamos a usar, por ejemplo, un formato para las instrucciones que tienen dos tipos de registros.

Típicamente uno de origen y uno de destino, pero son dos registros y un código de operación. Salté brevemente el inmediato, que ya voy a aprovechar y voy a poner inmediato de 8 para recordar que es de 8 bits. Salté este porque este es más sencillo de entender y vamos a hacerlo primero. Son dos registros y también incluye el NOT. Vamos a ponerle formato. RR. para decir que es un formato con dos registros. Si se fijan en las soluciones que ponemos típicamente, no le ponemos nombre a los formatos, pero en las otras instrucciones reales sí lo hacen. O sea que esta vez vamos a innovar.

Voy a innovar y le voy a poner nombre a los formatos. RR, por ejemplo, lo utilizan las instrucciones movr, load, save

## 00:10:02 – 00:15:06

y not. Y va a empezar con un opcode de 4 bits. Luego el registro 1. Y luego el registro 2. Y acá me tengo que preguntar, bueno, ¿cuántos bits le asigno al registro 1 y al registro 2? Como son 16 registros en total, al igual que con las instrucciones, se precisan 4 bits. para poder identificarlos. Y igual que en el caso del NOP, como me sobran cuatro vistas al final, los dejo en cero. Entonces con esto ya puedo determinar cada vez que en mi programa yo escriba save del registro 2 al registro 14, voy a tener una forma de almacenarlo en binario, poder cargarlo en memoria y que luego la CPU lo entienda.

Vamos a hacer el resto bastante rapidito porque en general esta parte es bastante automática una vez que la entiendan. Voy a llamar el formato registro RRR a estos de acá, a los de tres vías, desde el ADD al XOR. Voy a decir que las instrucciones que lo usan son el ADD, el SUB, el SHIFT LEFT, el SHIFT RIGHT, el OR, el AND y el XOR. Y decir, bueno, esto es exactamente igual que lo anterior, Pero en lugar de tener cuatro ceros al final, voy a tener el registro 3, que es el registro de destino. Registro 2 acá. Y luego registro 3.

Y aquí, 4 bits. 4 bits. Indefectiblemente, a medida que avanzo escribiendo, mi letra se va volviendo cada vez más... poco elegible, así que perdón por eso. Y para acondicionarme más voy a hacer el resto ahí. Bueno, quedan dos formatos. Uno que es para los altos, porque tienen solo un registro, y otro que es para el inmediato. Para los altos, esto sí es bastante universal. En general se le llama formato J, porque es para el formato de los jumps.

Bueno, puede haber varios. Las arquitecturas típicas no tienen todos los saltos iguales. Tienen saltos con diferentes formatos. Pero en esta es bastante sencilla. Vamos a ponerle opcode al principio. Recuerden que todas las instrucciones tienen que tener el opcode al mismo lugar. Por lo que expliqué de que la CPU cuando carga los 16 bits no tiene ni idea de que registro es y no puede decir Tal formato tiene el upload en un lado y tal formato tiene el upload en otro lado, porque todavía no sabe de qué formato está leyendo la instrucción.

El jump, el jump carry y el jump z. 4 bits más para acá. Y 4 bits nuevamente de ceros. Como se empieza a ver acá, sí es bastante ineficiente el RISC a veces, porque sobran muchos bits que no se utilizan, pero eso se compensa con la simplicidad de lo que es la implementación de la CPU. Decodificar cinco formatos donde todos tienen el mismo largo, Y estructuras bastante similares, por ejemplo el registro 1 está siempre en la misma posición, por lo menos traté de que fuera así. Simplifica bastante la decodificación. Distinto sería en una CISC donde de repente el NOP tuviera solo un byte. Bueno, donde tuviera que hacer una lógica diferente de cargar un byte en un lado, dos bytes en otro.

Donde los operandos tuvieran además otros modos de direccionamiento opcionales. Ya lo verán cuando vean Arquitectura 1886 y se fijen en los formatos de instrucción. Bueno, finalmente dejé el MOBI para el final. Le voy a poner el formato I. No porque sea particularmente más difícil, pero bueno, si es un poquito más distinto. El MOBI usa el formato I. Y acá tenemos que poner el opcode de vuelta en el mismo lugar. y ya aprovecho para mencionar que por más que la instrucción acá diga movi de inmediato 8 registro 1 que esto es un contrato si entre la definición de la arquitectura y el programador el programador tiene que escribir primero el inmediato y luego el registro una vez que se escribió esto el compilador puede usar el orden que quiera es decir yo

## 00:15:06 – 00:20:07

voy a poner primero el registro 1 acá Y luego el inmediato de 8 bits en el siguiente byte. ¿Por qué estoy haciendo así? Porque... Por obsesivo me gusta más que el inmediato de 8 bits esté en el segundo byte. No hay razón, en realidad. Podría estar acá los primeros 4 bits del inmediato de 8, acá los siguientes 4 bits del inmediato de 8 bits y al final el registro 1. Pero me parece que así queda más bonito los registros 1 siempre en el mismo lugar. Es más fácil de decodificar para el CPU. De vuelta, esto no causa problemas. Porque la arquitectura lo define así.

El programador escribe esto. El compilador, o mejor dicho, el ensamblador, una vez que va a pasar esto a binario, dice, OK, esta inmediato 8 registro 1, tomo el registro 1, lo pongo en los segundos 4 bits del primer byte, tomo el inmediato de 8 bits y los pongo en el segundo byte. Y la CPU ya sabe que lo tiene que leer. Así. Bien. La parte de arriba define un formato de instrucción para la CPU e indica el largo de la instrucción. Ya dijimos el largo de la instrucción. No lo escribí.

16 bits. Está implícito. Escribimos los formatos. Y lo último que falta, en realidad, para terminar, es asignarle un código de operación a cada instrucción. Para no hacerla larga, vamos a ponerla directamente... 0 0 0 0 al NOP y ir para abajo incrementando en 1. MOBI 0 0 0 1, MOBR 0 0 1 0. Podría ponerlo brevemente acá como ejemplo. 0 0 1 0, 0 0 1 1, 0 1 0 0. También los voy a tener que escribir porque en la parte 4 lo vamos a precisar.

Ah, me comí el 0, 0, 0, 0. Bueno, el último va a quedar como 0, 0, 0, 0. 0, 0, 1, 1, 0, 1, 1, 1, 0. Algo hice mal. Ah, me comí el 0, 0, 0, 0, 0. Acá. Bueno, nada, es parte del formato de instrucción definirle un código de operación a cada instrucción. También hay que definirle un código binario a cada registro, pero también vamos a hacerlo simple.

Vamos a decir R00 es el registro 0000 y el R15 es el registro 1111. La parte 4 nos van a pedir que, dadas ciertas instrucciones, ensamblemos. Y bueno, ahí vamos a precisar estos códigos binarios. Con eso se termina la parte A, que es la más fácil. La parte B dice, implemente en alto nivel un programa. Vamos a ver qué hora es. Bien. Implementa en alto nivel un programa que sume el contenido de memoria de las direcciones comprendidas en el rango 0xABCD hasta 0xEEF00 y almacena en la dirección 0x00FF el triple de dicha suma.

Vamos a hacerlo acá. Parte B. El alto nivel, ya saben que es típicamente C en este curso. Les pedimos que escriban en C, mejor dicho. Y vamos a hacer ese programita. Vamos a hacer void. Suma rango. Que tiene que escribir, perdón, tiene que leer los contenidos de 0xABCD hasta 0xEF00. sumar todo eso y guardar en la dirección 0x0d0ff comienzo short inicio 0xapcd ¿qué estoy haciendo acá?

estoy guardando la dirección de memoria del inicio del rango ¿y por qué en un short? porque las direcciones de memoria en esta CPU son de 16 bits el short saben que ocupa 16 bits entonces voy a mantener este voy a aprovechar el tamaño de la variable para ya guardar mi dirección de 16 bits y

## 00:20:07 – 00:25:09

mantener cierta coherencia en general como los registros de la cpu son de 16 bits voy a tratar de utilizar variables short para que la compilación tenga más sentido es decir Podría por algún lado poner un char de repente porque estoy usando una variable más chica, pero cuando yo compile eso, en realidad voy a tener que utilizar una variable short, un registro de 16 bits para almacenarlo. Entonces tiene sentido guardar todo en shorts. Por otro lado, la instrucción load utiliza... direcciones de memoria de 16 bits. Tiene sentido también tener una variable para la dirección que yo después la voy a utilizar.

Se va a compilar fácilmente al load que tenemos en la arquitectura. Bueno, shortFin igual 0x ef00. Luego precisamos una variable para la suma. que es donde vamos a ir guardando el resultado. No tiene nada raro. Un short para la dirección. Esto sería el pivot. Voy a dejar estas dos variables de acá arriba como las constantes.

Podría ir aumentando esta hasta llegar a esta fin. Voy a tener otra variable distinta que sea mi variable que voy a ir cambiando. Y dejen un pedacito, un poquito de lugar acá, porque voy a poner algo después. ¿Cómo sería el loop principal? Se puede hacer de muchas formas. Se puede hacer con un force, se puede hacer con un while. En este caso, tiene sentido tratar de hacerlo como un do while, porque voy a empezar desde esto hasta esto. Van a ver que eso trae problemas, pero es parte de lo que quiero mostrar en la parte C. Voy a hacer, bueno, repetir. suma es igual a suma más ¿qué quiero?

el contenido de la dirección de memoria apuntado por dir básicamente tenemos dos formas de hacer eso uno es poner mem que esto lo permitimos obviamente no compila en C porque mem en principio no está definido pero bueno deciros que ahí está la memoria global apuntada por esta dirección Eso es válido, lo permitimos. Si no, también pueden decir, ok, lo apuntado por dir. Si dir lo interpretamos como una dirección de memoria, es un short. Pero como las direcciones de memoria en esta arquitectura son de 16 bits, decimos, ok, lo apuntado por dir, es decir, interpreto este short como una dirección de memoria, digo, lo apuntado por esa dirección de memoria, se lo sumo a suma.

Y luego, habría que avanzar. Me habría que decir, ok, voy a leer lo siguiente de mi dirección de memoria. Y acá, uno de repente tendría la... ¿Cómo es? Justo... La tentación de poner dirimas más. Ok, tengo que sumar todos los continuos de memoria, sumo más uno. Pero eso es un problema. ¿Por qué? En principio, no dice nada la letra.

Pero lo normal es que si yo tengo 0xabcd acá, lo que quiero sumar son de a palabras de memoria. De vuelta, no está explicitado en la letra. Pero, la letra dice, sume el contenido de memoria desde lecciones comprendidas. Podría leer byte por byte e interpretar cada uno de estos bytes como un número de 8 bits. y sumar esto. Pero lo más razonable es sumar de a dos bytes. ¿Por qué? Porque es una arquitectura de 16 bits. Entonces, es razonable suponer que vamos a trabajar con palabras de memoria.

Entonces, tanto la dirección 0xabcd como la siguiente, que es la dirección abce, le puse un valor cualquiera, ¿no? Las vamos a leer como un único valor de 16 bits. Es decir, cuando yo hago un load, el load de la dirección 0xabcd me va a traer tanto estos 8 bits como estos 8 bits. Nuevamente, acá hay una suposición que no la expliqué, pero este es el momento de explicarla, que es que es una arquitectura con direccionamiento de bytes. Y esto es muy importante porque podría no ser así. ¿Qué quiere decir que sea direccionamiento de bytes? Quiere decir que para cada dirección de memoria, para cada byte de la memoria, se le asigna una dirección diferente.

Es decir, que si yo quiero tomar 16 bits desde mi memoria, voy a comprender las

## 00:25:09 – 00:30:11

direcciones 0xabcd y las siguientes 0xabce. Lo que estoy asumiendo es que cuando hago suma igual suma más asterisco dir, esto se va a implementar como un load de la arquitectura que va a traer 16 bits desde memoria y los va a guardar en un cierto registro. Y entonces va a traer tanto el contenido de 0xabcd como el contenido de abce. De vuelta, esto es razonable suponerlo porque las arquitecturas RISC típicamente trabajan así, es decir, traen la palabra de memoria. Pero además, la instrucción load dice, carga el contenido de memoria apuntado por registro 1 en registro 2. Y no aclara nada de si estoy guardando en la parte baja del registro 2 o en la parte alta.

Entonces, es razonable suponer que lo que se está cargando es todo el registro 2. O sea, que se está trayendo 16 bits de memoria. Esto es un montón de información. Hay varios conceptos involucrados. ¿Cuál sería la alternativa a que no hubiera direccionamiento de bytes? Bueno, la alternativa sería que cada una de estas direcciones de memoria, en lugar de tener 8 bits, comprendiera 16. Es decir, cualquier cosa acá y... Otro byte.

¿Está bien? Esto claramente es una representación. Sergio explicó en el teórico que las reuniones no son en realidad verticales. Esto es una representación. ¿Pero qué significaría que el direccionamiento no fuera byte? Esto significaría que el direccionamiento fuera de a palabra. Con lo cual, a cada dirección de memoria le corresponde una palabra de memoria. En este caso, una palabra es de 2 bytes porque la arquitectura es de 16 bits. Y si ese fuera el caso, ahí sí tendría sentido hacer dir más más. Porque yo tomé una parada de memoria y lo que voy a querer hacer en la siguiente iteración del loop, todavía no termina el loop, pero se entiende que esto es un loop, es fijarme simplemente en la siguiente dirección de memoria.

Volviendo a la suposición inicial, direccionamiento de byte, cada una de estas direcciones de memoria apunta a un byte diferente. Entonces, cuando yo hago suma igual suma por asterisco dir, me estoy trayendo tanto el contenido de 0xabcd como el de 0xabce. Y, por tanto, en la siguiente interacción del loop, voy a tener que dar la instrucción, perdón, el dato contenido a partir de abcf. Y para llegar de este valor, que era mi valor inicial, a este debo sumar 2. ¿Está bien? Este 2 lo voy a poner una variable, no porque sea variable, sino para poder poner un nombre que es bytes por palabra.

Podría ser una constante, obviamente. Pero me parece que escribirlo así se entiende más. Cuando vean el código, dirán, ¿por qué estoy sumando dos? Bueno, porque son los bytes que me ocupa cada palabra. Es decir, si yo leí esta dirección de memoria y me trajeron estos dos bytes, estoy comprendiendo de vuelta tanto 0xabcd como 0xabce. Y lo siguiente que tengo que leer es 0xabcf. Para poder leer estos dos bytes siguientes. Bien, esto es nuevo. Esto es de los conceptos más importantes del práctico o del ejercicio. Siempre que están leyendo de memoria, vamos a asumir prácticamente para todas las arquitecturas, excepto alguna excepción del práctico, que son direccionamiento de byte.

Y por tanto, si ustedes están iterando en un arreglo, ¿cuánto avanzan en la iteración? Depende de cuál es el ancho del contenido de cada elemento del arreglo. En este caso, La memoria la estoy tomando como un arreglo donde cada elemento tiene dos bytes. Porque son palabras de memoria. Bueno. Si se entendió eso, espero que sí. Es tan bárbaro.

Es de lo más importante de esta clase. Igual sigan mirando, por favor. While la dirección sea menor o igual que el fin. ¿No? Yo tengo que dirección es igual a inicio. Empiezo agarrando lo que está en inicio y sumo a 2. Si llego al final y llego exactamente al final, también lo leo.

## 00:30:12 – 00:35:12

Voy a verlo menos ahora. ¿Por qué dije eso? Porque si... ¿Cómo es? F00. Si F00 es una palabra... de memoria que empieza ahí y leo esa dirección, y si leo esa palabra voy a leer también el byte siguiente. Voy a estar leyendo implícitamente este 0xef01. El ejercicio debería estar pensado para que no pase esto, pero no, creo que tenés este problema. De vuelta, no cambia mucho.

Simplemente voy a, si llego a 0xef00 no lo voy a leer. Capaz que me trae algún problemita después para la compilación, pero lo vemos después. Bueno, y finalmente, una vez que tengo toda la suma, lo que tengo que hacer es guardarlo en la dirección 0x00ff, el triple de dicha suma. O sea que, para no alargar más el programa, vamos a poner que lo apuntado por fin. No, perdón. Hay otra variable short, destino. Igual 0x00ff. Y ahora tengo que decir si que lo apuntado por destino.

Es igual a 3 veces la suma. Acá estoy abreviando un poco en el sentido de que no estoy pensando mucho cómo voy a compilar esto, que en realidad es algo que conviene hacer. Conviene fijarse siempre en las instrucciones que tenemos disponibles y decir, multiplicación en realidad no tengo en la arquitectura. Debería probablemente pensar en cómo voy a implementar eso y ya hacérmela fácil en el alto nivel. En este caso, como no me da el pizarrón, voy a poner asterisco destino igual, 3 por suma, pero van a ver que esta parte de acá, este... Requiere varias instrucciones. En realidad todo requiere un montón de instrucciones porque el set de instrucciones es muy, muy limitado.

Parte C. Parte C dice lo típico que dicen estos ejercicios. Implemente en lenguaje ensamblador el programa de la parte B. Tomen esto y escribanlo ahora en este centro de instrucciones horrible que les damos. Esto que vamos a hacer ahora es compilar. Como ustedes compilan, si compilan en C, si compilan en GCC, hay varios pasos en realidad, pero el paso crucial es traducir esto al lenguaje ensamblador. Después hay otros pasos siguientes que son, dado el programa en el lenguaje ensamblador, pasarlo a binario. Eso se llama ensamblar.

Y luego está el proceso de cargar memoria, que también implica alterar levemente el programa para cambiar ciertas referencias, típicamente punteros. Eso lo van a ver mejor en sistemas operativos. Pero en este curso vamos a enfocarnos bien en compilación y en ensamblado. Esta parte que les dice implementen lenguaje ensamblador el programa de la parte B es la compilación. Tomar esto y compilar. En este... No sé por qué en este práctico usamos esa nomenclatura de decir implementen lenguaje ensamblador, pero más adelante del curso siempre decimos compile el programa anterior en la arquitectura con la que estamos trabajando.

Bueno. Y ahora... viene la parte interesante porque lo primero que hay que hacer, la primera instrucción es short inicio 0xabcd y lo primero que vamos a ver es que del set de instrucciones que tenemos disponible no hay nada que permita cargar 16 bits directamente en un cierto registro. Tenemos algo que te mueve 8 bits a la parte menos significativa de un registro Y ya está. O sea, cargar una constante, un inmediato de otra forma no tenemos. Entonces, ¿cómo formo, cómo puedo formar una constante de 16 bits con este set de instrucciones?

Si lo piensan un poco, probablemente lleguen, porque en mi experiencia la mayoría de los estudiantes ven esto bastante rápido, que con el shift left, pueden mover lo que está en partes menos significativas a la más significativa. Entonces, por ejemplo, si queremos armar, voy a empezar de abajo para arriba. Si queremos armar la palabra de 16 bits, 1, 1, 1, 1, 0, 0, 0, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0. Primero haríamos, OK, cargo el 1, 1, 1, 1, 0, 0, 0, 0.

## 00:35:16 – 00:40:16

En un cierto registro. Luego haríamos un shift left de esto hacia la izquierda de 8 bits, de 8 lugares, perdón. Y llegaríamos a 1, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0. Esto sería correr esto 8 lugares para la izquierda. Y luego le sumaríamos otro registro al cual le hubiéramos cargado en la parte baja el 1, 0, 1, 0, 1, 0, 1, 0. Voy a cambiar de marcador. Está bien, entonces, ¿esto qué incluye? Un movi acá, un shift left, un add y otro movi.

No específicamente en ese orden. Primero tendría que hacer este movi, luego el shift left, luego el movi este y luego así sumar los dos registros. Y una vez que sumo estos dos registros, llego a mi constante de 16 bits. Este, en este caso, la primera que tengo en el programa, que era 0xABCD. La tenemos que armar, ¿no? Hay que hacer esto para cada constante de 16 bits. O sea, que imagínense lo poco poderoso de este set de instrucciones, que se necesitan 5 instrucciones assembler, 5 renglones, para lograr armar una constante. ¿Está bien? Vayamos a esta parte de acá y empecemos a implementar.

Dijimos que lo primero que hay que hacer es cargar la parte alta de lo que yo quiero. MOBI 0xAB en un cierto registro. En este caso voy a poner... Voy a aprovechar que ya lo tengo medio prehecho para no equivocarme tanto en los números de registros. R15. Acá puedo agarrar uno cualquiera. Esto es un auxiliar. En Assembler con punto y coma pueden poner comentarios. Yo lo que voy a hacer es poner comentarios luego de las líneas que me parezcan clave. En este caso estoy haciendo un auxiliar. No lo voy a poner.

Si no te queda todo escrito de este lado es bastante difícil de seguir. Disculpen que también sé que voy a precisar un poquito de espacio a la izquierda de estas instrucciones para algo que viene después. R15. Luego dijimos, bueno, cargar la parte baja a otro registro. 0xbc, perdón, cd. A otro registro, también auxiliar en este caso. Luego dijimos hacer un shift left de esto, de 7 lugares hacia la izquierda. Pero si se fijan en el set de instrucciones, el shift left no recibe un inmediato. No puedo decirle, ah, shift left es del R15, 7 lugares, así nomás.

El 7 lo tengo que cargar también... en otra instrucción en otra instrucción no perdón en otro registro lo voy a cargar en este caso en el R13 y acá si le voy a poner no todavía no luego shift left ahora sí de el registro R15 que contenía esto R13 lugares Siete lugares. Y voy a guardar el resultado en el registro 01. Y luego sí, cuando haga el add, o podría ser un OR también, entre R01, R14, y guarda el resultado en R01, ahí sí voy a decir que R01 es inicio.

Es la variable inicio. Que acá definí como inicio. Nada más me llevo 5 líneas, 10 bytes, cargar un ABCD en una variable. Y ahora, haría solo lo mismo para esta. Pero acá, los buenos docentes dijimos, ok, vamos a ahorrar líneas, vamos a dejar estas últimas en 0, 0. Y eso van a ver que reduce un poquitito el trabajo. Porque, por ejemplo, vamos a dar movi. r15, perdón, movi de 0xef hacia r15. Estoy reutilizando este, ya no preciso la mitad alta para nada. Voy a reutilizar el registro. Y ahora, como el 7 también lo tengo cargado, puedo reutilizar eso también y decir, ok, corro 7 lugares hacia la izquierda, este r15 y lo voy a guardar en el r02.

Y voy a decir que R02 es fin.

## 00:40:18 – 00:45:17

El shift left te deja ceros en la parte menos significativa. O mejor dicho, ingresas ceros por la derecha. Y en este caso, como estoy corriendo... ¿Por qué estoy corriendo de 7 lugares si tengo que hacer 8? Olvídense lo que dije de 7. No sé por qué puse 7. Son 8. Es un byte entero que tengo que correr. Me piró la croqueta. Si corro 8 lugares hacia la izquierda del R15, ahora sí estoy dejando 8 ceros en la parte menos significativa y dejo en R2 el fin.

¿Qué otras constantes necesitamos? Necesitamos el 0xff para destino. O sea que vamos a ponerlo por algún lado acá abajo. Vamos a poner... Creo que el R07 me va a quedar libre. Vamos a ver el MOBI de 0x... FF al R07. Y acá decimos, ok, R07 es destino. ¿Qué más? ¿Qué otra constante tenemos? Hay una constante más que todavía no apareció.

Voy a dejar un lugarcito acá para armarla. Y luego hagamos suma, dil inicio y bytes por palabra. Pongamos... Para inicializar la suma, es decir, ponerla en cero, podemos hacer movi con cero. Se puede hacer perfectamente eso. Vamos a hacerlo para movi 0x00 al registro R03, que en las notas le puse para suma. Luego... Inicio. Ah, pensé que había otro igual cero.

Bueno, no hay otro igual cero, entonces voy a aprovechar así lo que quería decir con respecto al cero. Hay otra manera muy típica en la cual inicializamos con cero, que es decir, XOR de un registro en sí mismo. Esto, el XOR de algo consigo mismo, da siempre cero. Si se fijan, le ponemos valor arbitrario a... al registro y si lo hacemos consigo mismo, el XOR bit a bit es que si los bits son iguales, el resultado va a cero. Entonces, si estoy haciéndolo consigo mismo, siempre va a ser 1 XOR 1 o 0 XOR 0, que en ambos casos va a cero. Eso le van a dar bastante las soluciones porque el...

No sé, nos gusta hacerlo así. Típicamente es un poquitito más eficiente hacer XOR o en algunas arquitecturas el XOR es más... compacto de ensamblar y te ahorras unos bits. No lo tienen que hacer. No es obligatorio. Pero sí entiendan que nosotros lo usamos. A veces cuando hacen XOR, si se hace XOR entre un elemento consigo mismo, el resultado va a ser siempre cero. Y es una forma en la cual solemos inicializar variables en serio. También lo pueden hacer con movi, como expliqué acá arriba.

Bien. Luego venía... short dir igual inicio vamos a poner moverre porque es el la instrucción para mover de registro a registro lo que era inicio y lo vamos a guardar en una variable en un registro que le vamos a usar como variable para la variable dir r04 igual dir y luego tenemos que cargar la constante 2 Le voy a poner R12 al byte point de la instrucción. 12 fijo. Está bien, hasta acá tenemos las primeras cinco.

Son bastante sencillas. Excepto por lo que había que hacer para cargar el inicio y el fin. Podríamos un poquito agrupar. Esto es opcional simplemente para entender semánticamente lo que estamos haciendo. Es decir, estas 5 instrucciones son un bloque lógico para mí para cargar el R01. Estas otras dos cargan el fin. Luego esto carga destino. Y a partir de acá va a empezar la compilación del do while. El do while empieza con esta suma. Con lo cual, primero tenemos que, para poder sumar, la variante de suma ya la tenemos, pero necesitamos el contenido de memoria de la dirección dir.

Eso se hace con la instrucción load. Y voy a hacer un pedacito acá abajo y después paso para allá. Vamos a hacer load. Acá siempre que estén trabajando

## 00:45:18 – 00:50:19

con, vayan a la cartilla cuando estén en load del server, porque tienen formato diferente. Típicamente, el load carga el contenido de memoria apuntado por registro 1 en registro 2. O sea que lo primero que pongo es la dirección de memoria y luego el destino. Pero el save es al revés. El save dice, Guarda el registro de uno en el destino. Es decir, lo de la derecha semánticamente siempre es el destino, pero se invierte en qué caso ponemos un valor y en qué caso ponemos una dirección de memoria. Porque en el load el destino es un registro y en el save el destino es una dirección de memoria.

A mí me confunde un poco, entonces les recomiendo leerlo siempre. Load de... lo que está apuntado por la dirección, el registro 04 y lo vamos a traer a un registro auxiliar. Puede ser por ejemplo el registro 05. Y voy a poner por acá que el R05 es lo apuntado por dir. Luego le voy a sumar ADD de R04 con el R05 No, me faltaba... Está bien. Lo quiero cargar en suma, perdón. Suma es el tercer 3.

Suma más lo apuntado por dirección, lo guardo también en suma. Vamos a venir para acá para terminar de hacer esta parte. Luego, si tengo que incrementar en 2 los bytes por dirección, vamos a hacer add de... A dir, que es el registro 04. Le tengo que sumar el registro 2, que es el 12. Y ahora viene la parte difícil. Yo hice esto y esto. Ahora es while dir menor que fin.

Si vamos, esto es un salto condicional. Cuando vean un if, un while, un for, un doRepeat, van a ver que al final obviamente tienen un salto condicional o incondicional en el caso del while. Pero en el caso del doWhile acá saltan hacia arriba en un caso y en el otro caso siguen. Así que vamos a tener que tener una forma de alterar el flujo del programa y para eso se usan los saltos condicionales. Tienen jamCarry y jamSetup. El JamCarrie dice, hace un salto a la dirección apuntada por registro 1 si la bandera C vale 1. Y el JamZ dice que hace el mismo salto si la bandera Z vale 1. ¿Cómo podemos formar dir menor que fin con esas banderas?

La idea va a ser siempre hacer una operación aritmética lógica que setee de forma inteligente la bandera que permite hacer el salto. La más fácil de usar, si esto fuera igual, si esto fuera un igual igual acá, sería mucho más fácil porque es simplemente restar fin menos dir y ver que z valga 1. La bandera z sirve mucho para verificar igualdades, porque si resta un elemento menos el otro y me da 0, significa que, y se prendió la bandera z por consiguiente, significa que los elementos son iguales. Pero ahora hay que hacer eso para, hay que buscar otra forma para hacer con el menor. Y acá en realidad no nos afamos de usar un truquito, digamos, truquito porque no lo explicamos en el teórico.

Pero sí una casualidad es de la resta en complemento a 2. Si yo estoy restando algo que es más chico que otro algo, en este caso voy a restar 0, 1, 0, menos 1, 0, 0. 0-0 da 0, 1-0 da 1, 0-1 es no puedo hacerlo y tengo que hacer un borrow out. Esto se hicieron en el taller del tema correspondiente. Se ve lo que es el restador y que toda resta tiene el concepto de borrow out. Bueno, si yo lo de arriba no lo puedo restar, le tengo que pedir prestado a alguien.

Pero si no tengo más bits, ¿qué pasa? Simplemente lo anoto como que le tuve que pedir prestado. Esto no se puede hacer, lo pido. Y este borrow out normalmente se guarda en el carry. Voy a escribir. Un segundo. Es decir, típicamente es en la resta. Y si hay borrow out, este borrow out queda guardado en la bandera carry. O sea que... me estoy acercando a lo que se precisa. Si yo estoy restando algo, si esto es a y esto es b, si a menor que b, entonces, carry igual 1.

## 00:50:20 – 00:55:21

Al hacer la resta, ¿no? Esto se parece bastante a lo que precisamos acá. O sea, yo, si hago dir menos fin y me da que carry es igual 1, significa que tengo que seguir. Tengo que seguir en el loop. Y si me da el carry es igual cero, sigo. ¿Me siguen ahí? Voy de vuelta.

Esta parte a mí parece difícil, por lo menos. La resta me implica que si yo resto la de arriba menos la de abajo y no lo puedo hacer, hay un borrow out que se guarda en el carry. Eso me permite deducir que si yo resto A menos B, y A efectivamente es menor que B, entonces se prende la bandera carry. Esto es exactamente lo que vamos a hacer. Si yo resto dir menos fin y resulta que dir es menor que fin, entonces carry se va a prender. Cuando haga el sub, es decir, la resta en assembler entre dir menos fin, Y el resultado me dice que carry es igual a 1.

Entonces significa que voy a tener que saltar hasta acá arriba. Y eso es muy conveniente porque hay una función, hay una instrucción que dice, salta si la bandera C vale 1. Y efectivamente, si yo pongo el jump carry acá, si imaginen que estoy escribiendo un jump carry, por algún lado del código que voy a escribir, si ese carry vale 1, voy a volver hacia acá. Y si el carry vale 0, voy a seguir. Va a ser exactamente lo que queremos. En general, no les ponemos problemas que tengan que usar esta bandera carry, porque bueno, acordarse de que el gorro out queda en el carry es un poco complejo. En general lo que pasa es que vamos a trabajar con arquitecturas que tienen mejores saltos.

Saltos que son más entendibles, más fáciles de usar y más mnemotécnicos, como en 8086. O en su defecto, en estos programas, a veces les pedimos que usen el jump 0. O sea, que usen la bandera Z, que es mucho más entendible, en mi opinión. Entonces vamos a volver a lo que estaba escribiendo. Tenemos que hacer restar dir menos fin. Sub dir, que es el r0,4. Menos fin, que es R02. Y una pregunta que se hacen es ¿dónde lo guardo? La gracia es que no lo puedo guardar en ningún lado que me sea muy relevante. Porque yo este resultado lo quiero descartar. No me interesa el resultado en realidad.

Me interesa que se prenda la bandera carry. Lo voy a guardar en el R00 para descartarlo. Lo que me interesa de acá es que seteo bandera carry. Sí, de carry. ¿Está bien? Y de la forma que expliqué. Luego hago jump carry y acá otro problema. Es decir, si el carry está en 1, tengo que saltar acá, al do. Tengo que volver a hacer esta instrucción, que es el inicio del do.

Pero ahora, ¿qué valor tengo que poner acá para poder saltar hasta acá? Acá, de vuelta, si se ponen a hacer este ejercicio, ustedes empiezan a hacer este ejercicio, van a llegar acá y van a decir, pa, me faltan un montón de cosas. Porque si primero que nada hay que saber el valor de esta dirección y luego poner ese valor de esa dirección en un registro. Porque el JamCard recibe un registro. Vamos a poner un registro acá, uno que no haya usado, el 8. Y por ahora no tiene valor, ¿no? Todavía no lo cargamos.

Y vamos a, en este pedacito que dejamos acá, cargar el rejito 08. Pero luego, ¿con qué valor cargamos el rejito 08? Y acá van a ver que es como medio el huevo y la gallina. Porque vamos a decir, ok, C por letra, que el programa empieza en la dirección 0x000000. Lo cual significa que la siguiente dirección es, la siguiente instrucción, perdón, es 0002. ¿Por qué 2? De vuelta, lo mismo que he explicado hace un rato de que cada instrucción de memoria, perdón, cada dirección de memoria se asigna a un byte diferente. Como la instrucción MOBI y todas las demás instrucciones tienen 16 bits, ocupan 2 bytes de memoria y para alcanzar la siguiente instrucción tengo que avanzar 2 bytes, no 1.

## 00:55:21 – 01:00:20

Voy a El MOBI, si se acuerdan, empezaba con un byte que tenía el opcode y luego el registro 1. Esto es el MOBI sub 0, que es el primer byte. Luego viene el inmediato de 8 bits. MOBI Sub 1. Inmediatamente después va a empezar el otro MOBI. La siguiente instrucción que es el MOBI 0xR14. Pero estas dos son parte de esta instrucción de acá arriba y por tanto la siguiente empieza en el 0002.

¿Está bien? Acá hay un detalle también que no me voy a meter, pero el orden en cual van estos bytes depende de la arquitectura, si es little endian o big endian. No lo voy a explicar acá, pero solo voy a mencionar que estos bytes podrían estar al revés. Nada más, dentro de la palabra. Entonces dije que la instrucción movi, esta empieza en la 0000 porque te dice que el programa se carga, la letra te dice que el programa se carga en la 0000. Luego 0002. La siguiente instrucción empieza en 0004. La siguiente instrucción en 0006.

La siguiente en 0x0008. La siguiente en 000A. Esto también es muy fácil equivocarse y decir, ok, 0010, porque nos olvidamos que estamos trabajando en hexa. Pero si yo pongo 0x, es hexa. O sea que es el siguiente 000C. 0x000E. Y acá viene la parte que yo digo que es medio huevo y la gallina. Porque yo quiero saber qué valor hay acá. Qué valor hay. Les recuerdo por qué estamos haciendo todo esto. Queremos saber qué número va acá para poder poner ese número en R08.

Pero ese número lo tenemos que poner en esta parte. O sea que, dependiendo de cuántas instrucciones ponga, es qué valor tengo que poner acá. Y dependiendo de qué valor vaya acá, es qué valor ponemos en R08. Tal vez medio... Pero vamos a asumir que son cinco instrucciones. Igual que este pedacito acá arriba. Vamos a usar el auxilio. Voy a escribir el esqueleto del código sin ponerle valores. Acá iría la parte alta de la dirección que tengo que armar. Guardado en R15. Luego la parte baja de la dirección que tengo que armar.

Guardado en R14. Luego... Ah, miren. Este no lo tengo que guardar porque ya lo tengo guardado en R13, por suerte. Van a ser solo cuatro instrucciones. Luego shift left de el valor de 15, tres lugares en R01. No, R01 era por si lo quería en inicio, perdón. Esto es en el R08, que es lo que yo quiero poner en Jam Carry. Y luego add de el R08, que por ahora tiene solo cargado los bits más significativos.

Con R14, que es el byte menos significativo, con sí mismo. Es decir, byte alto de la dirección, byte bajo de la dirección, destino de la dirección. Y acá, incluso sin haber cargado esto, sí puedo saber cuántas instrucciones tengo en el medio. O sea que si esta era 0x000e, esta es 0x0010, esta es 0x0012, esta es 0x0014, esta es 0x0015, 6, 0x0018, esto está genial, 0x001A, casi hago el 20, 0x001C, 0x001E.

Y ahí esa es la instrucción que me interesa, ese es el valor que me interesa cargar en R08. Podría haber sido más inteligente y decir, aseguro los primeros dos bytes van a ser cero, entonces me ahorro esta parte del shift left. Podría haber sido más inteligente. No lo fui. Así que acá simplemente voy a poner cero en R15. O sea, no. El santo botón no hace nada. Y en R14 vamos a poner el 0x1e. ¿Ok? Como dije recién, esto podría haber sido más corto.

Todo esto podría haber sido un mail. 0x001e. Y ahora sí. Como cargué en R08 el 001e, acá, si el carry vale 1, es decir,

## 01:00:23 – 01:05:22

si dir menor que fin, vamos a poner salto, Seteo la bandera carry C. Vamos a escribirlo con rojito. De esta forma. Donde C es igual a dir menor que fin. Es decir, la bandera carry me va a capturar esa condición. Si dir es menor que fin, que es lo que yo quiero que pase para saltar de vuelta hacia arriba, porque tengo que mantenerme en el loop mientras dice menor que fin. Eso va a quedar capturado en carry. Si carry vale 1, esto va a saltar a la dirección, al registro de R08, que es este inicio del loop.

Si no salto, si carry es igual 0, significa que dir es mayor, igual que fin, y por tanto tengo que salir del loop. Y podemos proceder a hacer el final. short destino igual 0x00ff. ¿Eso lo guardé en algún lado? Sí, en el R07. Esto ya lo tengo, ya lo hice acá arriba. O sea que, también una aclaración, esto no fue una compilación súper, súper, súper estricta, porque yo lo moví un poquito de lugar. Estos son cosas que los compiladores hacen, vamos a ver, sobre todo al final del curso, para optimizar un poco la ejecución a veces. El compilador se puede tomar la libertad de mover instrucciones de lugar, siempre y cuando no afecte al resultado del programa.

En este caso... En este caso no hice para optimizar nada, sino porque venía cómodo ya poner todas las direcciones juntas. Así que vamos a hacer el final. Destino igual 3 por suma. Cuando escribí 3 por suma, dije que me estaba metiendo en un lío porque esta arquitectura no tiene multiplicación. Y es cierto. Tenemos add y shift left. Valor a igual a por 3. Lo podemos resumir como a igual a más a más a.

Funciona bien. O a igual a por 2 más a. El por 2 es un shift left de un lugar hacia la izquierda. En este caso no vale la pena hacer un shift left y luego sumar. Pero si tuvieran que hacer algo como a igual, en un mundo paralelo, a igual a por 2. 33, por ejemplo, quizás sí les conviene decir que esto es a por 32 más 1 y que por tanto esto es un shift left de 5 lugares. ¿Por qué?

Porque 2 a la 5 es 32 y multiplicar por 32 es multiplicar por 2 a la 5 y multiplicar por 2 a la 5 es hacer shift left de 5 lugares. En este caso no vale la pena, en este caso vale mucho la pena. Hemos puesto algún examen alguna vez donde tienen que hacer A por 5, A por 7 y les queda más cómodo hacer esto que estar escribiendo sumo, sumo, sumo, sumo, sumo 7 veces, sobre todo si aparece varias veces en el código. Vamos a hacerlo simplemente con sumas porque es mucho más práctico en este caso. Son tres, son dos sumas nada más. Tenemos que calcular tres por suma que lo vamos a guardar en un cierto registro. Vamos a poner add.

¿Dónde está la suma? En el registro. Cero tres. Sumamos R03 con R03. O sea, hago suma más suma y lo guardo en un cierto registro que no haya usado. Creo que el 09 no lo usamos todavía. Y luego R09 lo podés sumar con R03 y guardar nuevamente en el R09. Así que acá tenemos R09.

R09 igual 3 por suma. Y ahora solo falta guardar eso en la dirección destino. Con la instrucción save que dice save guarda el registro 1 en la dirección de memoria apuntada por registro 2. Save el R09 que es lo que queremos guardar. En la dirección de memoria apuntada por el registro 2. Y el registro 2 tiene que ser el destino. R07. Bien. Esto es un pedacito de acá. Esto es de acá arriba.

Y ahí quedó. ¿Esto qué era lo que está acá?

## 01:05:24 – 01:10:24

Ah, la iniciación de las variables. Bien. Es otro bloque conceptual distinto. Bien. Bueno. Con esto habría terminado. Típicamente las instrucciones, los programas que vamos a ver más adelante van a terminar con un read. Para simbolizar que estás saliendo de una cierta función que te invocaron con una instrucción call. Me estoy adelantando pila.

Para los programas más simples que no tienen red, lo que vamos a hacer es asumir que esto vive en un programa donde estás ejecutando solo esto en la CPU. Y si yo ejecuto esto en una CPU, lo que va a proceder a hacer la CPU después de hacer el save es ejecutar lo que haya siguiente en memoria. La CPU no va a parar. Va a decir, OK, después de esto tengo que cargar la siguiente instrucción y la siguiente y la siguiente. Pero la siguiente instrucción y la siguiente y la siguiente típicamente son... basura, porque no hay nada escrito. Entonces, lo que vamos a hacer es un loop infinito de dejar el programa en su lugar. Es decir, voy a hacer un jump hacia una instrucción anterior y no hacer nada, quedarme acá.

Para poder hacer esto, tengo que usar un registro y saltar hacia una dirección que tengo que saber qué dirección es. O sea, esto que empezamos a hacer acá hay que seguirlo. 0x0020 0x0022, 0x0024, 0x0026, 0x0028, 0x002A, 0x002C, 0x002E. Vamos a saltar a esta. Y en esta vamos a hacer un MOBI. de 0x2e al registro 10 y acá vamos a ir jump a lo que diga el registro 10 3, 0 repito un poquito lo que pasa acá cargo 2e en registro 10 y salto, o sea que esto se va a quedar en loop infinito haciendo esto.

De vuelta, ¿por qué hicimos esto? Porque si no lo poníamos, la CPU iba a seguir ejecutando lo que seguía en memoria, que iba a ser basura, que eventualmente puede romper todo, ¿no? Porque eventualmente la basura, o sea, la basura quiere decir bits arbitrarios, casualmente pueden tener el valor de save, que puede salvar y alterar el contenido de una cierta instrucción. Luego eso puede haber un jump y volver hacia ahí. Puede pasar cualquier cosa. También puede quedar por pura suerte en loop infinito, pero lo más probable es que no. Deben dejarlo en loop infinito en estos programitas. Bien.

Bueno, parte 4. La parte 4 es muy sencilla. Esta es la parte gruesa del programa, la parte de gruesa del ejercicio, que es agarrar el ejercicio de, bueno, programar con palitos y piedras, básicamente. No tenés... Tenés Movies, Shift y Ads. Y nada más... Quizás lo que conviene hacer, si les parecen muy largos los ejercicios, si no tienen tiempo de hacer todo, practiquen fundamentalmente los saltos condicionales. Esto vale la pena repasarlo porque, sobre todo con el tema de la resta, cada vez que lo hagan lo van a tener que pensar. Después, más adelante en el curso, vamos a ver 80-86 y ahí van a ver que hay saltos que son mucho más amigables.

No va a ser un dolor de cabeza. cada vez que hagan el ejercicio. Pero mientras sea en el práctico 6, que las instrucciones son mucho menos poderosas, sí va a ser más difícil. Así que bueno, por lo menos en los otros ejercicios traten de hacer la parte de los saltos condicionales. Después el resto de las compilaciones pasan a ser automáticas. Si yo tuviera otras constantes que crear, sería repetir este bloque. sumas y restas y mover. Sí, también es más sencillo. Pero la parte de generar las banderas para hacer los saltos hacia las direcciones correctas, eso es bastante más difícil.

Bueno, la parte 4 dice implementa en lenguaje de máquina las primeras 7 instrucciones del lenguaje, perdón, del programa de la parte C. O sea, esto ya no es lo preciso. Solo preciso... El assembler. Les había dicho que pasar del código de alto nivel al código de bajo nivel es compilar. Lo que vamos a hacer ahora es ensamblar. Es tomar estas instrucciones que están escritas acá y ponerlas en binario. Y para eso tengo que usar el formato de instrucción de la parte A. Es decir, tanto el ensamblador como la CPU utilizan el formato de instrucción como

## 01:10:24 – 01:15:19

subcontrato. Dicen, dado lo que está acá, yo pongo el binario que dice el formato. Eso es lo que hace el ensamblador. Y la CPU es dado el binario, interpreto y ejecuto. Pero las dos se basan en un acuerdo de decir, bueno, qué va en cada parte. Pongamos. Instrucción 1. MOBI. Esta es la parte 4, ¿no? O parte D. MOBI. 0xab15. Perdón, r15.

Y yo acá a esto le he puesto el formato I. No voy a poner cada vez qué formato es, pero sí esta vez lo voy a aclarar. Es el formato I que empezaba con un opcode. Luego tenía el número del registro, que este es el 15, que es el 1111. Y luego el inmediato de 8 bits, que es 0xA1010 y luego B1011. Ya asumo que voy a pasar de hexadecimal a binario. Lo tienen así. Que esto lo saben casi que de memoria ya. Faltaría ver cuál es el opcode del MOBI. Que ahora lo vemos. Por ahora voy a dejar todos los opcodes sueltos. MOBI 0XD AR14 Esta es la instrucción 2.

También esto van a ver inmediatamente que es muy repetitivo. Acá vamos a poner el 14, el registro 2 y acá CD. Opa, sí, 1100, 1101. Luego MOBI 0x08 AR13. AR13. AR13. El R13 es uno menos que esto. 1, 1, 0, 1. Y el 0x08 es 0, 0, 0, 0. 0, no. 1, 0, 0, 0. Luego viene shift left, add, movi, shift left.

Vamos a hacer shift left de R15, R13, R01. Este formato es el RRR que era Opcode, registro 1, registro 2, registro 3. Acá va el opcode como en todos lados. Luego R15. Que si se acuerdan, a ver, no lo expliqué, no, pero lo expliqué hace mucho rato. La manera de codificar los registros fue simplemente tomar el número y ponerlo en binario. El R15 es el 1111, el R14 es el 1110 y el R13 es el 1101. Acá tenemos R15 a R13 y lo guardo en el 0001 que es el registro 1. Luego ADD.

R01. R14. R01. Van haciendo agua mis rectángulos. 1110, que es el 14. Y esto lo guardo en R01. Voy 5. Vamos que faltan 2. MOBI. de 0xEF hacia el R15.

Estoy de vuelta en el formato I. Tengo que recordar que primero pongo el registro y luego pongo EF. Y la última es el shift left este que está acá, de vuelta. R15, R13, R02. Este ejercicio de ensamblar se lo podemos pedir. Típicamente lo pedimos. Capaz que no pedimos siete instrucciones, pero sí dos o tres. Dos por tres va. Y tienen que saber tomar el formato de instrucción y traducir las instrucciones a binario.

Me faltan los opcodes, que son movi, shift left, add y esos tres. El movi era el 001, el add es el 5 y el shift left es el 7. Teniendo eso, movi es el 1, 001, 001, add es el 5, 0101 y shift left es 0. Bien.

## 01:15:25 – 01:17:21

¿Cómo ven la parte de acá? Está trivial. Simplemente saber que entienden cómo se pasa de acá hasta acá. Más importante o más interesante para el curso, me parece que sepan si este es el proceso de ensamblado. Cuando ustedes compilan en GCC, se les va a devolver ya un binario. O sea, en realidad hace dos procesos. La compilación y el ensamblado. Por curiosidad, si quieren probar a hacer gcc-s, eso va a darles solo la compilación de su archivo y les va a devolver algo de esta forma.

Es decir, un archivo assembler, pero con otra arquitectura. Típicamente van a dar, no sé, una IA64 y les va a dar otros códigos de operación, otros números de registros. Pero bueno, pueden hacer esto y mirar porque es interesante. ¿Qué más? Ejercicios interesantes del práctico. El 3 es particularmente difícil. Si sienten que saben bien del tema y quieren hacer uno solo, el 3 está bueno. Y después son todos parecidos. Creo que el más complicado en términos de assembler quizás sea este. No es la lógica, la lógica es muy fácil.

Pero sí la parte de eso de, bueno, tengo que mantener los valores de las adicciones de memoria para poder armar las constantes de los saltos. Eso sí creo que es bastante especial de este ejercicio. Los demás tienen dificultad en los programas y por consiguiente a veces también en la compilación. Pero bueno, son cinco ejercicios nomás. bueno, spoiler esto lo estoy haciendo antes de publicar el práctico de este año quizás este práctico tenga alguno más porque la verdad está bastante cortito así que bueno terminamos por acá y muchas gracias
