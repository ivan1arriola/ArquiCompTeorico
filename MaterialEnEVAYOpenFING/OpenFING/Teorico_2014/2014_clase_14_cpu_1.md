---
id: "T06_2014_clase_14_cpu_1"
curso: "Arquitectura de Computadoras"
categoria: "por_tema"
tema_codigo: "T06"
tema: "Máquina lógica general, Von Neumann, CPU e instrucciones"
tipo: "teorico_2014"
anio: 2014
numero: 14
titulo: "Clase 2014 #14: CPU I"
duracion: "02:12:14"
fragmentos: 26
subtitulos: 1618
palabras: 11372
fuente_vtt: "OpenFING/Teorico_2014/vtt_originales/2014_clase_14_cpu_1.vtt"
archivo_jsonl: "OpenFING/Teorico_2014/2014_clase_14_cpu_1_fragmentos.jsonl"
---

# Clase 2014 #14: CPU I (2014)

- **Tema:** T06 — Máquina lógica general, Von Neumann, CPU e instrucciones
- **Tipo:** Clase teórica (2014) | **Año:** 2014 | **Duración:** `02:12:14` | **Fragmentos:** 26 | **Palabras:** 11372
- **VTT original:** `OpenFING/Teorico_2014/vtt_originales/2014_clase_14_cpu_1.vtt` | **JSONL RAG:** `OpenFING/Teorico_2014/2014_clase_14_cpu_1_fragmentos.jsonl`

> **Nota para agentes de IA:** Transcripción automática depurada en párrafos sin invención ni corrección académica del texto hablado. Contrastar términos técnicos contra `02_Apuntes_Teoricos/` y citar `id` + marca temporal.

## Índice de bloques (5 min)

| Bloque | Rango | Palabras | Inicio texto |
|---:|---|---:|---|
| `p001` | `00:00:16 – 00:05:18` | 518 | Buenas noches. El viernes estuvimos viendo la arquitectura de Von Neumann. ... |
| `p002` | `00:05:19 – 00:10:21` | 488 | Para empezar, uno que es sustancial, que es básico. ¿Cuál es? No es tan dif... |
| `p003` | `00:10:23 – 00:15:24` | 444 | Muy bien, entonces, 6 de instrucciones, muy importante. Ahí dijimos que hab... |
| `p004` | `00:15:24 – 00:20:25` | 465 | a registro y a memoria. Eso quiere decir que lo que viene en la instrucción... |
| `p005` | `00:20:25 – 00:25:25` | 412 | los modos de accionamiento, la entrada y salida, el tipo de instrucciones y... |
| `p006` | `00:25:25 – 00:30:30` | 521 | Implementa un conjunto de operaciones simples o básicas, llamémosle, a part... |
| `p007` | `00:30:30 – 00:35:32` | 434 | registro. O sea, yo no puedo forzar a que la CPU use ese registro en la sum... |
| `p008` | `00:35:32 – 00:40:34` | 435 | tiene todo, ¿no? Está conectado, está todo conectado. Y esa máquina secuenc... |
| `p009` | `00:40:34 – 00:45:48` | 418 | las diferencias entre las filosofías de diseño RISC y las filosofías de dis... |
| `p010` | `00:45:48 – 00:50:48` | 554 | la dirección de la instrucción el compañero dijo está en un registro yo dij... |
| `p011` | `00:50:48 – 00:55:50` | 486 | tengo que ir a buscar ahora, es la anterior instrucción que ejecuté. Y por ... |
| `p012` | `00:55:50 – 01:00:50` | 483 | directo a memoria, directo a registro, tengo distintos lugares donde puedo ... |
| `p013` | `01:00:55 – 01:05:54` | 475 | Dijimos que el Fitch hace la lectura de la instrucción. También debería ser... |
| `p014` | `01:06:15 – 01:10:13` | 282 | Vamos a ver un ejemplo de cómo se organiza internamente, o sea, cómo se con... |
| `p015` | `01:12:26 – 01:17:26` | 21 | Gracias. Gracias. Gracias. Gracias. Gracias. 22 minutos. bueno, a ver, pegu... |
| `p016` | `01:17:31 – 01:22:31` | 511 | incluye en este diagrama solamente lo que tiene que ver con los recursos de... |
| `p017` | `01:22:31 – 01:27:30` | 536 | No. El programador no puede usarlos, son registros internos de CPU. Esos no... |
| `p018` | `01:27:33 – 01:32:37` | 546 | Sí, es completo. Tiene el AND y tiene el NOT A. O sea, con el NOT A y el AN... |
| `p019` | `01:32:38 – 01:37:40` | 275 | 1 cuando el resultado es negativo. Son la bandera de negativo y la bandera ... |
| `p020` | `01:37:40 – 01:42:40` | 418 | ¿Qué significa? Hoy cuando dijimos, ¿qué era hacer un fetch? ¿Qué era hacer... |
| `p021` | `01:42:40 – 01:47:30` | 439 | memoria no estoy jugando esto, estoy jugando esto entonces tengo que coloca... |
| `p022` | `01:47:54 – 01:52:52` | 447 | Bien. ¿Y qué más tengo que hacer en la etapa de fecho? ¿Puedo hacer la etap... |
| `p023` | `01:52:55 – 01:57:59` | 311 | para que sea el run out del destino y el negro en C en 1 para activar el bu... |
| `p024` | `01:57:59 – 02:03:00` | 546 | ¿Ok? Entonces, si ustedes fueran a hacer un diseño así, en medio, llamémosl... |
| `p025` | `02:03:00 – 02:07:56` | 499 | despejarlos obrando las direcciones y para eso usan las máscaras que decimo... |
| `p026` | `02:08:03 – 02:12:14` | 408 | tengo 24 señales para controlar esto es darle un valor a esas 24 señales, 0... |

---
## 00:00:16 – 00:05:18

Buenas noches. El viernes estuvimos viendo la arquitectura de Von Neumann. Al final de la clase vimos también la arquitectura de Harvard, que como decíamos el viernes, en nuestra opinión es una variante de la arquitectura von Neumann que impacta sobre el rendimiento, sobre la capacidad que tiene de procesar, como vamos a ver más adelante, pero que en definitiva no cambia la esencia de lo que es la arquitectura von Neumann, porque en definitiva esa arquitectura sigue ejecutando instrucciones, sigue teniendo una unidad central de proceso, memoria y entrada y salida.

¿Se acuerdan cómo llegamos al concepto de arquitectura, en particular la arquitectura de Goldman? ¿Por qué fuimos hacia allí? Nosotros habíamos partido de la definición más general posible de una computadora que era ¿qué? Una máquina lógica general programable. ¿Y cómo llegamos a la existencia de una CPU, de la memoria, de la entrada-salida y eso? ¿Cómo pasamos de un caso a otro? O sea, de una situación a otra. ¿La máquina lógica general programable qué era?

Correcto, que ese enfoque, si bien teóricamente era el nivel de abstracción más alto que podíamos tener, la definición más abstracta de la computadora... no era practicable, o sea, no era implementable en la práctica por el tamaño de los dispositivos de hardware, en particular de las memorias, ya sea en ROM o RAM, que rápidamente conducía esa aproximación teórica. Y entonces surgía la disciplina de arquitectura como una forma de lograr construir en la práctica la computadora. Y ahí decíamos que las computadoras desde tiempos bastante lejanos en términos informáticos se construyen siguiendo las directivas, siguiendo los lineamientos que definió John von Neumann en la construcción de la EDVAC a partir de la ENIAC y de allí surgió un concepto arquitectónico, una forma de construir las computadoras que, dado que se originan los trabajos de este matemático, entonces se lo denomina arquitectura von Neumann.

Y dijimos que con algunas diferencias, naturalmente, a nivel tecnológico, a nivel de implementación, a nivel de ciertas mejoras, a nivel conceptual no ha cambiado gran cosa desde aquella época hasta los modernos procesadores que tenemos hoy en día. Y lo que nosotros vimos el otro día fueron las características, además de tener tres bloques constructivos, la CPU, la memoria y la entrada y la salida, vimos las características, o sea, qué elementos permitían atribuirle a una arquitectura von Neumann en particular sus características distintivas, o sea, qué caracteriza cada diseño basado en la filosofía de diseño von Neumann.

La arquitectura von Neumann es como una especie de marco, una especie de guía hacia los diseñadores de computadoras, en particular a los diseñadores de la unidad central de proceso y del sistema de memoria, que los guía a esa filosofía de diseño, pero que tiene grados de libertad, o sea, pueden tomar decisiones en el diseño y por eso se consiguen computadoras distintas, se consiguen en particular procesadores, CPUs distintos unos de otros. Y así mencionábamos una serie de ítems, una serie de elementos que pueden marcar la diferencia entre una implementación y otra. Repasemos brevemente cuáles son esos elementos que mencionábamos el pasado.

## 00:05:19 – 00:10:21

Para empezar, uno que es sustancial, que es básico. ¿Cuál es? No es tan difícil de deducir, ¿no? ¿Cuál es la esencia de Von Neumann? ¿La esencia de la filosofía de diseño von Neumann se basa en qué? Por favor, de a uno, que no se atropellen. ¿Perdón? Esos son los bloques constitutivos. Pero atrás de esos, o sea, esos bloques constructivos responden a una concepción o a una idea. ¿Esa idea cuál es? Conviven con ellos todos los días.

Sí, es la de ejecutar programas. concebidos como una secuencia ordenada de instrucciones, de sentencias, de comandos a un hardware que va a interpretarlo, que lo va a llevar adelante. Y a través de esos algoritmos, a través de esos programas, por más que el hardware no tenga toda la potencialidad o todas las operaciones que yo pretendo realizar en forma nativa, a través de programas puedo lograr operaciones más completas o más complejas que las que el hardware dispone de por sí. Esa es la idea von Neumann esencial, la idea del algoritmo, la idea de la secuencia ordenada de instrucciones. Por lo tanto, la esencia de von Neumann son las instrucciones.

Y por tanto, ¿cuál le parece a ustedes que puede ser la principal característica de una implementación von Neumann? el conjunto o el set de instrucciones. Claramente, o sea, si justamente la gracia que tiene Von Neumann es ejecutar instrucciones, bueno, ¿qué instrucciones puedo ejecutar a nivel ese, a nivel del lenguaje de máquina, que es el nivel más bajo en el cual un programador puede actuar? Entonces, el conjunto de instrucciones, claramente, es una característica que diferencia una implementación Von Neumann de otras. Y en la práctica, en la práctica nuestra, cotidiana, esa diferencia que hay en el set de instrucciones, ¿qué consecuencias tiene? Ninguna.

Vivimos con eso tranquilamente, no pasa nada. Por ejemplo, ustedes descargan una aplicación, un videojuego para el PC y después lo instalan en la tablet y funciona. ¿Por qué? Porque el procesador que tiene la tablet es distinto, tiene un set de instrucciones distinto que el set de instrucciones que tiene el PC. Uno usa un procesador, o sea, en CPU Intel, de la familia x86, y el otro usa un procesador ARM, o algo que se parezca a eso. Entonces, claramente, el set de instrucciones genera la compatibilidad que se puede llamar la compatibilidad binaria.

O sea, o si... Una máquina puede ser binaria o compatible si el código ya compilado al nivel del lenguaje de máquina puede ejecutar en una u otra máquina de forma indistinta. Eso está determinado por el set de instrucciones, obviamente. Y si bien, después vamos a ver, cuando veamos, por ejemplo, x86 y demás... las mismas familias del mismo fabricante puede dar variantes en cuanto a alguna instrucción más o menos, lo que acá estamos hablando son de la compatibilidad gruesa, ¿no? O sea, cuando el 6 de instrucciones es radicalmente distinto.

## 00:10:23 – 00:15:24

Muy bien, entonces, 6 de instrucciones, muy importante. Ahí dijimos que había dos filosofías de diseño de 6 de instrucciones. ¿Cuáles? No escuché. ¿Sí? Bien, RIS y SISC. Perfecto. ¿Qué otra característica que está muy vinculada al ser instrucciones? Digamos, puede ser objeto de diseño, puede ser objeto de toma de decisiones por parte de quien diseña una arquitectura One New Market. ¿El largo de qué?

El largo de la instrucción. Sí. ¿Y más en general? ¿La cantidad de qué? La cantidad de instrucciones es una característica del set de instrucciones. El formato de instrucción. Efectivamente. ¿El formato de instrucción de qué habla? Esa característica es relacionada a qué. ¿A qué de las instrucciones? A la codificación de las instrucciones.

Y de allí entonces la codificación de las instrucciones tiene características como ser la que dijo el compañero, el largo. ¿No? Y ahí podemos analizar el tema del largo desde el punto de vista de la cantidad de bits y desde qué otro punto de vista. Si es fijo, si es variable. ¿No? ¿No? ¿Y qué otra característica, por ejemplo, podemos distinguir en un formato de instrucción?

¿Qué otro estilo, si quieren, de diseño? La cantidad operando las instrucciones. ¿Cuáles son las dos variantes clásicas? De 2 y de 3. Bien. ¿Cuál es la diferencia entre tener 2 y 3 operando 2? origen. Perfecto. Cuando tengo dos operandos en el formato de instrucción, solamente puedo poner dos operandos, el resultado se escribe, se sobreescribe, digamos, o sea, se escribe en uno de ellos. O sea, en uno de los operandos de origen.

Perfecto. Bueno, ¿qué otra cosa caracteriza un arquitecto de Von Neumann? El set de registros, exactamente. El conjunto de registros que vamos a tener a disposición de las instrucciones. ¿Qué otra característica tiene una implementación particular de una arquitectura Wall Newmark? Los modos de diseñamiento. ¿Y eso a qué se refiere? Exacto. Es la forma que en la instrucción quedan referenciados, quedan señalados los operandos que van a participar de la operación.

Tanto como operando su origen, eventualmente, como operando su destino. Bien. ¿Cuáles son los tres formatos o los tres modos de diseñamiento básicos? ¿Inmediato? ¿Y? Directo e indirecto. Muy bien. ¿Quién me dice cuál es el inmediato? Viene el operando, o sea, el valor del operando viene codificado en la instrucción. Perfecto. ¿Qué significa modo de accionamiento directo?

¿Qué es lo que viene en la instrucción en ese caso? la dirección donde está el operando. Bien, ¿y qué dos variantes tenemos del modo directo? La memoria principal, en realidad. Más que fija, si es una memoria fija es muy rara. Bien, efectivamente, el modo de accedimiento directo tiene dos variantes,

## 00:15:24 – 00:20:25

a registro y a memoria. Eso quiere decir que lo que viene en la instrucción es el identificador de un registro que dice, ok, el operando está contenido en el registro. O en la instrucción viene la dirección, una dirección de memoria. El operando está en esta dirección. Bien, ¿y el indirecto cuál es? ¿Qué es lo que viene en la instrucción en el caso del modo de excedimiento indirecto? Bien. O sea, en términos generales, en el modo de seguimiento indirecto, lo que viene en la instrucción es la dirección de donde está la dirección del operando. ¿Y cuántas variantes tiene?

Teóricamente tiene dos. En la práctica tiene solamente una, que es el registro. O sea, el indirecto, como dijo el compañero acá adelante, es... En la instrucción viene identificado el registro donde está guardada la dirección de la plana. Bien, y finalmente había un cuarto modo de examinamiento que en realidad era una combinación de dos. ¿Cómo se llama y es combinación de qué? ¿Sí? Indizado y es combinación de... Sí, es combinación del indirecto con el directo a memoria. Ok.

Y finalmente habíamos mencionado un par más de características de una arquitectura von Neumann. ¿Cuáles serán? El manejo de entrada y salida. ¿Y qué más? Y el manejo de interrupciones. Perfecto. Bien, entonces, hoy lo que vamos a ver, vamos a seguir profundizando los aspectos que tienen que ver con la unidad central de proceso. La arquitectura de una computadora es más amplio que la arquitectura de la unidad central de proceso, del procesador, de la CPU, como quieran llamarlo.

Sin duda, la unidad central de proceso es un elemento sumamente importante y determinante en la arquitectura de una computadora. Entonces, muchas veces... Cuando hablamos de la arquitectura de la computadora estamos hablando, sin hacer demasiada distinción y sin entrar en detalles finos, de la arquitectura de la unidad central de proceso. Y hoy vamos a estudiar lo que se llama organización de la CPU. ...o de la unidad central de proceso.

Y acá de entrada conviene... ...precisar los siguientes términos. ¿Qué entendemos por arquitectura? ¿Y qué entendemos por organización? En realidad... El uso que vamos a hacer de estos dos términos es un uso convencional, o sea, es una convención, porque el término general de arquitectura también podría aplicar a lo que después vamos a determinar organización, como vamos a ver. Cuando nosotros hablemos en general de arquitectura de una CPU, en particular de una unidad central de proceso, nos vamos a estar refiriendo a lo que el programador de bajo nivel conoce, o si se quieren, necesita conocer de esa arquitectura para poder, o de esa CPU, perdón, para poder escribir programas de bajo nivel que funcionen.

O sea, para poder utilizar el set de instrucciones, el conjunto de registros,

## 00:20:25 – 00:25:25

los modos de accionamiento, la entrada y salida, el tipo de instrucciones y demás para escribir programas. O sea, la arquitectura es lo que se ve a nivel del programador. Es lo que tengo disponible para a nivel de lenguaje de máquina poder hacer programas. Mientras que la organización tiene que ver con cómo se implementa en hardware, cómo se implementa en circuitos lógicos esa unidad central de proceso para que haga lo que la arquitectura visible dice que hace. Entonces, por ejemplo, si la arquitectura de la CPU tiene la instrucción suma y es de tres operandos que suma los dos primeros y lo guarda en el tercero y esa arquitectura, esa instrucción tiene un cierto código binario que la codifica y hace referencia a tal y cual registro como origen y tal registro como destino La organización, digamos, nos describe cómo es el hardware dentro de la CPU que logra ejecutar esa instrucción y el resto de las instrucciones.

O sea, es cómo se implementa a nivel circuital la parte interna, digamos, de la unidad central de proceso. ¿Se entiende la diferencia entre arquitectura y organización? En realidad, uno también podría llamar que la organización es una arquitectura, porque en definitiva se refiere a cómo construyo los circuitos necesarios para hacer algo. Pero bueno, vamos a tratar de hacer esta distinción para referirnos a eso. En el curso... Este va a ser el único momento que vamos a bajar más adentro de la arquitectura visible. El tema de este capítulo, organización de la CPU, es la única vez en el curso que vamos a mirar adentro de la CPU.

Después nos vamos a conformar con mirar afuera. Vamos a conformar con saber cómo escribo programas Y no nos va a preocupar tanto saber cómo logra ejecutarlos. En este capítulo vamos a intentar entender cómo logra ejecutar los programas una unidad central de proceso. ¿Ok? Bien. Nosotros ya vimos algo de la unidad central de proceso. Ya dijimos qué de ella, qué es lo que habíamos ya mencionado. La CPU. ¿Por qué elementos estaba compuesta?

¿Por cuáles elementos está compuesta? Exacto. Teníamos algo que llamábamos ALU. algo que era el banco de registros y la unidad de control. Esto era la CPU. Entonces, Vamos a reiterar algunos conceptos e introducir algunos nuevos respecto a estos tres elementos.

Primero, la unidad aritmética y lógica. ¿Qué dijimos que hacía? ¿De qué se encarga adentro de la CPU? ¿Él es responsable de qué? Bien.

## 00:25:25 – 00:30:30

Implementa un conjunto de operaciones simples o básicas, llamémosle, a partir de las cuales... Antes de decir eso, conviene señalar que esas operaciones básicas son las que las instrucciones usan, o sea, las que puedo hacer directamente mediante una instrucción. Por ejemplo, suma. Por ejemplo, resta. Por ejemplo... Desplazamiento de bits. Por ejemplo, ¿qué más? And bit a bit. Por ejemplo, or bit a bit.

Por ejemplo, multiplicación en algún caso, división en algún caso. No todas las CPUs tienen. Pero esas son las operaciones básicas que hace. Y que una instrucción, digamos, en su formato de instrucción, tiene... Parte de los bits de codificación destinados a lo que se llama el código de operaciones. Es decir, qué es lo que va a hacer la instrucción. Y en muchos casos de instrucciones, ese código de operación va a estar vinculado con lo que tiene que hacer la ALU. La instrucción de suma hace la suma. La multiplicación hace multiplicación.

El AND hace el AND. ¿Por qué? Porque utilizan la ALU para hacerlo. Después, si necesito una operación más compleja que no esté implementada en la ALU, tengo que hacerla mediante un programa, que es una colección, una secuencia ordenada de instrucciones. Cada una de ellas hace una operación básica que, correctamente encadenadas, me genera una operación más compleja. ¿OK? Las ALUs, dijimos, se caracterizan por qué elemento. que de alguna manera también impacta sobre esa misma característica de la CPU y por tanto de la arquitectura.

Sí, pero más, digamos, eso puede ser un elemento, pero hay otro elemento más significativo a los efectos de caracterizar la arquitectura. Sí, el tamaño de operandos, básicamente, que soporta. Así hay ALUs de 8 bits, de 16 bits, de 32, 64. OK. Bien. Entonces, eso es lo que respecta a la ALU. Lo que tiene que ver con los registros. Los registros, decíamos, son posiciones de memoria especiales, posiciones de memoria que, por su ubicación dentro de la propia CPU, tienen ventajas respecto a su velocidad de acceso, son de acceso prácticamente instantáneo, entre comillas, o sea, a la misma velocidad que el reloj de la CPU tenga, que es lo que marque la cadencia del reloj de la CPU.

Mientras que el acceso a memoria, a otras posiciones de memoria, puede tener un impacto importante. porque no van a tener la misma velocidad de acceso, las memorias principales son más lentas que la memoria que se usa para los registros, con lo cual tiene esa característica. Los registros, luego vamos a profundizar más cuando dentro de un rato veamos cómo se implementa alguna cosa de estas, algún ejemplo de implementación. Los registros se pueden clasificar en tres categorías. Los registros visibles son aquellos que el programador puede manipular directamente en las instrucciones. O sea, que los puede usar como operando origen o como operando destino de las instrucciones que el programador de bajo nivel decide utilizar.

También hay algunos registros que son parcialmente visibles. ¿Qué quiere decir esto? Quiere decir que el programador no los puede manipular libremente en las instrucciones. Pero las instrucciones o algunas instrucciones tienen un efecto lateral sobre el

## 00:30:30 – 00:35:32

registro. O sea, yo no puedo forzar a que la CPU use ese registro en la suma, por ejemplo. Pero hay otras instrucciones por allí que de alguna manera modifican el valor de ese registro. ¿Ok? Por eso se llama parcialmente visible. O sea, el programador es consciente de la existencia de ese registro porque hay instrucciones que alteran su valor pero no lo puede usar libremente, o sea, no puede disponer de él. ¿De acuerdo? Y finalmente tenemos los registros internos, o registros invisibles, si quieran.

que son registros que usa la CPU para lograr su objetivo, digamos, pero que el programador no puede manipularlos ni es consciente de su existencia. O sea, salvo que haya estudiado esta materia. Acá le vamos a contar algunos registros internos, pero si no... Alguien que quiera conocer cómo programar la máquina bajo nivel, el lenguaje de máquina, no tiene ni por qué conocer la existencia de esos registros. No hacen a la parte visible de la arquitectura que es lo que se puede programar. ¿Ok? Bien. Y finalmente, la unidad de control.

El otro día cuando la presentamos, ¿qué dijimos que hacía en una CPU? Sí, más en general. Estoy de acuerdo, eso lo hace. Pero quiere una definición más genérica. Ejecuta las instrucciones. O sea, la línea de control es responsable de lograr que la CPU ejecute las instrucciones. Por tanto, va a tener que ir a buscar las instrucciones, va a tener que hacer lo que tengan que hacer, guardar resultados, etc. En realidad, la unidad de control, esa máquina, va a ser responsable de ejecutar Lo que se llama el ciclo de instrucción.

Que es algo que vamos a ver en breve a continuación. Pero antes, adelantemos algo. La unidad de control, dijimos también el otro día que era que... ¿Qué? Una máquina secuencial, exactamente. Entonces, esa máquina secuencial, que es la unidad de control, se puede implementar de dos maneras. Ustedes que conocen de máquinas secuenciales. Si yo les dije, tienen que construir esta máquina secuencial. que tiene que hacer esto.

¿Cómo lo harían? Bien, sí, con metodología, que consistirá en... hago el diagrama de estados, paso la tabla de estados, codifico entradas y salidas y estados, defino con eso la tabla de transiciones y de salida, elijo los flip-flops y a partir de ahí tengo las tablas de verdad y... Con Carnot logro minimizar los circuitos y con eso tengo mi máquina de estados. Esa forma de construir se llama lógica cableada. ¿Por qué se llama lógica cableada? Porque de alguna forma, fíjense que el diseño que ustedes hacen tiene compuertas,

## 00:35:32 – 00:40:34

tiene todo, ¿no? Está conectado, está todo conectado. Y esa máquina secuencial va a ser exactamente aquel diagrama de estados que ustedes diseñaron. Ahora, supónganse que ustedes terminan de diseñar o lanzan al mercado la nueva CPU fantástica y viene la gente de venta y se dice, no... Sabés que los programas están demandando una nueva instrucción. Ahora está de moda la instrucción que no se hace... No tenía el XOR. Ahora necesitamos el XOR.

No la tenía. Entonces, ustedes, ¿qué tienen que hacer en ese caso? Volver a hacer todo. Tienen que borrar todo, hacer todo de vuelta, porque ese circuito está hecho específicamente para eso. ¿Ok? Vamos a poner un desafío, a ver. Dije que hay una segunda forma de hacer esto. Una segunda forma de diseñar unidades de control. Si ustedes tuvieran que arriesgar, apostar, ¿cuál sería esa otra forma de diseñar CPUs?

¿Qué? ¿Qué? Lógica programable, sí. Tiene algo que ver con eso. Pero la lógica programable no te salva hacer el diseño de vuelta. Te permite con el mismo hardware reprogramarlo. La lógica programable te permitiría eso. Pero no te salva... de hacer el diseño de nuevo. Yo estoy planteando una solución que me salva hacer el diseño nuevo totalmente. Le hago un pequeño cambiecito y sigo. Una pista.

¿En qué diseño arquitectónico estamos? Von Neumann. ¿No? ¿Cuál es el principio filosófico de diseño de Von Neumann? ¿Qué? Las funciones, no. Lo dijimos hace un rato. ¿Ya se olvidaron? Los programas, ¿no? O sea, Boy Newman dice, el viejo querido divide y conquistarás, ¿no? O sea, tengo un problema, entonces ese problema lo resuelvo con una máquina más simple, con operaciones más simples y con una secuencia de operaciones más simples.

Entonces, si yo tengo mi vía de control, que es una máquina secuencial compleja, porque para ejecutar todas las instrucciones, sin duda, es una máquina secuencial compleja, ¿qué puedo hacer? ¿Qué? Puedo construir una máquina secuencial más simple y un programa que haga de unidad de control. Eso se llama lógica microprogramada. Después vamos a profundizar en eso más adelante, pero para adelantarles la idea de eso es que las instrucciones que la unidad de control ejecuta, lo hace a partir de un microprograma de los cuales hay uno por cada instrucción que la unidad de control tiene que ejecutar.

O sea, por cada tip, por cada una de las instrucciones definidas en la arquitectura, la unidad de control tiene un programa llamado microprograma, porque está compuesto por microinstrucciones, que logra que esa instrucción específica se ejecute. Esta diferencia de lógica cableada y lógica microprogramada también es una de

## 00:40:34 – 00:45:48

las diferencias entre las filosofías de diseño RISC y las filosofías de diseño CISC. Si ustedes tuvieran que apostar, ¿cuál es RISC y cuál es CISC? ¿Cuál dirían que es cada una? No. Microgramada no es RISC. RISC es lógica cableada. ¿Por qué? Porque la máquina es más simple. Exacto. Y entonces la filosofía es lo más rápido posible.

Todo el software. Pocas instrucciones y todo al software alto nivel. Al de lenguaje de máquina para arriba. ¿Y qué logran? ¿Qué pasa? La microprogramación, vos pagás un precio. ¿Qué precio pagás? Que a nivel de frecuencia de reloj, precisás ejecutar un microprograma. O sea, precisás más pasos para lograr el mismo efecto que podrías lograr en menos pasos en la lógica cableada. Entonces hay un tema de performance, hay un tema de rendimiento que hace que la filosofía RISC apunte a la lógica cableada.

Después vamos a volver y creo que va a quedar más claro el tema cuando veamos cómo se construye internamente una CPU dentro de un rato. Por ahora, vamos a revisar el famoso tema este del ciclo de instrucción. ¿Qué es el ciclo de instrucción? El ciclo de instrucción... es una secuencia de etapas o de tareas o de actividades, o si quieren es la secuencia de actividades, que la unidad de control debe llevar adelante para lograr ejecutar una instrucción.

Hay muchas desagregaciones de la tarea básica de ejecutar una instrucción en etapas o subetapas. Nosotros vamos a ver una, después vamos a ver más adelante otras variantes. Y la que vamos a ver comienza por el principio, como corresponde. Cuando la unidad de control tiene que empezar a ejecutar una instrucción, ¿qué piensan ustedes que es lo primero que tiene que hacer? Saber cuál es.

Bien. Sí. Estoy de acuerdo. Bien. ¿Alguien sabe cómo sabe? El programa va a estar cargado en algún lado. Perfecto. Entonces, como el programa va a estar cargado en algún lado, la instrucción que va a ejecutar está en algún lado. Bien. Por lo tanto, lo que tiene que conocer de la instrucción es qué. ¿Dónde está?

¿Y eso se llama? Dirección. Tiene que conocer la dirección de la instrucción que va a ejecutar. Perfecto. La dirección de la instrucción... ¿Dónde está? ¿Dónde piensan ustedes que puede estar? Perfecto. En los registros. En algún registro. Bien.

Efectivamente. En realidad, habría dos respuestas posibles a esta pregunta. Una es la que dijo el compañero. El otro lugar posible, ¿cuál sería? En la memoria. A ver, explícate. a ver

## 00:45:48 – 00:50:48

la dirección de la instrucción el compañero dijo está en un registro yo dije estoy de acuerdo puede estar en otro lugar vos decís en la memoria en qué memoria En la memoria principal. ¿Y en qué lugar de memoria principal? En un lugar fijo de la memoria. Bien. Eso teóricamente sería posible siempre y cuando la dirección de la memoria donde estuviera la dirección de la propia instrucción, la instrucción que vas a cargar, fuera una dirección fija. Suponga que está de acuerdo. No sé, se nos ocurrió que en la posición cero de memoria, ahí, en la posición cero de memoria, guardamos la dirección de la instrucción.

Ok. Teóricamente eso es posible. ¿Te parece una buena solución de ingeniería? Lo que digas, te voy a pedir que lo argumentes, así que vos elegís. No, ninguno. No. Yo lo que digo es que la dirección de la instrucción a ejecutar se guarda siempre, se guarda a posición cero. ¿No? En la memoria. Un concepto básico, esa dirección cero de memoria, ¿qué yo tendría que hacer siempre?

Tendría que ir a buscar, por cada instrucción que yo vaya a ejecutar, tendría que ir a buscar la dirección allí. ¿Y qué más todavía? ¿Qué tendría que hacer además? Guardar en ese lugar la dirección de la próxima instrucción que tendría que ejecutar, porque esto... Acá estoy razonando con una instrucción, pero un programa es una secuencia de instrucciones. Exacto. Entonces, ¿cómo responderías mi pregunta? ¿Es una buena solución de ingeniería?

No. ¿Por qué? Porque tardás mucho tiempo. Justamente, los registros que hacían acortaban el tiempo. Y de hecho, fíjate que ese registro o esa posición de memoria que sería... el que contiene dirección de las instrucciones, se tiene que leer y actualizar en cada instrucción que ejegutes. Entonces, posiblemente sea la posición de memoria más actualizada que haya en tu programa. Razón de más para tenerla en el banco de registros. En particular, el registro se llama IP o PC.

IP es Instruction Pointer, punto de instrucción. IPC es Program Counter. contador del programa. Ese registro es un registro parcialmente visible y está en el banco de registros. Bien, descartada la memoria principal por razones que acabamos de esplayar. ¿Cuál sería para ustedes el otro lugar donde podría estar la dirección de la instrucción a ejecutarse ahora? En la ALU. ¿La ALU de qué se encarga? Operaciones básicas. No tiene nada que ver con direcciones.

Es una pregunta difícil de contestar. Esta es difícil por 500. ¿Cómo lo podrías poner dentro de la unidad de control? Por ejemplo, si hay un registro, ¿no? O sea... Claramente no es memoria principal y no es un registro porque el registro ya está. Tiene que ser otra cosa, otra entidad. Si es una ROM, marchamos porque la ROM solamente se lee. No, no es ROM. Bueno, no creo que sea tan fácil para ustedes contestar esto. El otro lugar donde puede estar la dirección de la instrucción que voy a ejecutar ahora es en la instrucción anterior, la que acabo de ejecutar.

Porque o está en una memoria, registro o memoria, dijimos registro por razones tecnológicas de performance, o está en algo del programa. ¿Qué es el programa? Las instrucciones, o sea, El único que puede conocer cuál es la próxima instrucción a ejecutarse, que es la que

## 00:50:48 – 00:55:50

tengo que ir a buscar ahora, es la anterior instrucción que ejecuté. Y por eso puede estar ahí. Hay muy pocas arquitecturas, aunque conozco alguna, que implementa eso de que la dirección de la siguiente instrucción que va a ser ejecutada está contenida en la instrucción. O si quieren leerlo al revés, la dirección de la instrucción que tengo que ejecutar ahora está contenida en la instrucción que acabo de ejecutar. Bueno, las arquitecturas que nos interesan en este curso y en general en la vida, usan un registro parcialmente visible para tener. Ok, entonces respondimos la pregunta de ¿dónde tengo que ir a buscarla?

¿La actividad cuál es? Ir a buscarla. Ya sé dónde tengo que buscarla. Pero claramente, si yo no voy a buscarla, si no voy a leer la instrucción, las instrucciones no se guardan. Las instrucciones. Se guardan todas en la memoria principal. O sea, siempre están en la memoria principal. Entonces, tengo que hacer algo con eso. Tengo que ir a leer la memoria principal y esa actividad recibe el nombre en inglés de Fetch, que es justamente ir a buscar.

Entonces el Fetch... Lo que hace es ir a buscar la instrucción que tiene que ejecutar la CPU. Y traducido en acciones específicas. ¿Eso qué significa? Para traer la instrucción, ¿qué hago? ¿Qué hago? No. ¿Leo qué? Leo la memoria principal en la dirección contenida en el IP. Leo la palabra o lo que sea, en función de cómo sea el formato de instrucción, que está contenida en esa dirección que está almacenada en IP.

Y esa lectura lo traigo hacia la CPU. Después vamos a ver un detallecito ahí. Pero el segundo paso, ¿cuál sería? Yo leí la instrucción. En realidad, ¿qué es lo que leí? Leí una cadena de bits, un conjunto de bits. ¿Qué es la instrucción? No. Leí el código binario que codifica la instrucción. Leí un código binario. Ese código binario tiene los campos que haya definido en el formato de instrucción.

Tendrá un código de operación, un operando este, modo de hicimiento tal, bla, bla, bla. Y entonces, ahí es donde yo sé qué tengo que hacer. Entonces, una vez que leo el código binario, ¿qué tengo que hacer a continuación para poder estar en condiciones adecuadas? de llevar adelante la operación tengo que decodificar es lo conocido como decode entonces de ese decode de esa tarea que tengo que hacer, ¿qué información voy a obtener? Voy a obtener el código de operación. Eso me va a decir, por ejemplo, cuál es la operación que tengo que hacer a nivel del ALU o algún otro elemento del hardware.

Voy a también leer los operandos. ¿Y qué voy a saber de los operandos? voy a exactamente saber dónde los ubico. Capaz que son inmediatos o capaz son registros o capaz son memoria. Porque dependiendo si el formato de dirección es inmediato, es indirecto o es

## 00:55:50 – 01:00:50

directo a memoria, directo a registro, tengo distintos lugares donde puedo obtener o voy a requerir obtener el operando, el valor del operando. Entonces, en caso que alguno, algunos en principio, pero en particular algunos de los operandos, tenga modo de discernimiento directo a memoria. Antes de lograr llevar adelante la operación y decirle al ALU sumá o restá o multiplicá, ¿qué voy a tener que hacer? Voy a tener que ir a memoria a leer el operando o los operandos. Esa etapa o esa tarea, esa actividad, es la denominada read.

Es leer los operandos en memoria, o sea, los operandos fuente que tenga en memoria. Entonces, tengo la instrucción porque hice el fetch. Ya sé qué voy a hacer porque le hice el decode, la decodificación. Ya fui y leí los operandos que estaban en memoria. ¿Qué puedo hacer ahora? Que estoy en condiciones de hacer. Ejecutar. O sea, puedo efectivamente llevar adelante la operación. Realizar la operación que me piden. Esta tarea... Se llama execute.

Pero fíjense que se refiere a la ejecución en sí misma, o sea, a realizar la operación pedida. Todo lo anterior son tareas preparatorias para lograr la ejecución. Porque para poder ejecutar tengo que saber que tengo que operar, tengo que... O sea, tengo que tener una instrucción, tengo que decodificarla, tengo que saber qué tengo que hacer y tengo que conseguir esos parámetros. Una vez que ya tengo todos esos elementos, entonces ejecuto la operación. Y una vez que tengo el resultado de la operación, o sea, la ALU realizó el cálculo, ¿qué tengo que hacer? En particular, si el operando destino es una ubicación de memoria. Tengo que escribir el resultado en la posición de memoria que corresponda.

Esa tarea se llama write. Bien. Este ciclo de instrucción de cinco etapas es un ciclo clásico, que normalmente la máquina secuencial, la unidad de control, en caso que implementara este ciclo de instrucción, lo que haría sería una tarea por cada ciclo de reloj. O sea, algo capaz que no dijimos en forma explícita, pero... Las computadoras son máquinas secuenciales sincrónicas. O sea, tienen reloj. Fue aquella discusión que dijimos que...

diseñar circuitos secuenciales asincrónicos es mucho más complejo. Imaginando la complejidad enorme que tiene una computadora es prácticamente imposible pensarla sin reloj. Por eso las computadoras son circuitos secuenciales con relojes asincrónicos. Entonces, ese reloj de alguna forma va a marcar la cadencia de las actividades que haga la CPU y en particular va a marcar la cadencia de las actividades que lleva adelante la unidad de control dentro de la CPU. Y en cada ciclo de reloj, vamos a ver que hay algunas variantes, pero en cada ciclo de reloj vamos a hacer una de las actividades.

Entonces, esto va a ser Fetch, Decode, Read, Execute, Write. Fetch, Decode, Read, Execute, Write. Hay dos detalles del ciclo de instrucción que conviene señalar.

## 01:00:55 – 01:05:54

Dijimos que el Fitch hace la lectura de la instrucción. También debería ser algo más que eso. ¿Qué piensan ustedes que es otra actividad vinculada directamente al fetch que tiene que hacer la CPU, en particular en el control. Sí, tiene que actualizar el punteo de instrucción. O sea... Actualizar el PIP, el punto de instrucción, el Instruction Pointer, es una actividad que tiene que ocurrir en algún momento del ciclo de instrucción. Muchas veces ocurre en el Fetch.

O por ahí cerca. Después vamos a ver también, más adelante, algunos... algunas particularidades del tema este de cuándo actualizo el puntero de instrucción. Y cuando dije que yo leo la instrucción en la actividad de fecha, leo la memoria y qué hago con eso. Fíjense que yo voy a precisar El código binario de la instrucción en la etapa de decode, obviamente para decodificar la instrucción. Pero también voy a precisar eventualmente el código binario en la etapa de read, ¿para qué?

Para determinar la dirección donde tengo que buscarlo operando. Y voy a precisar de vuelta el código de operación en el execute para de alguna forma instruir adecuadamente a la ALU a realizar la operación que está establecida. Y también lo voy a precisar en el write, eventualmente, para saber la dirección donde tengo que guardar el resultado. Yo no voy a estar leyendo la memoria de la instrucción cada vez. No tiene sentido que yo cada vez lea la instrucción. Entonces, cuando hago el fetch, ¿qué tengo que hacer con la instrucción? Guardarla. ¿Y dónde se piensan ustedes que tengo que ir a guardarla? En un registro.

Y ese registro es un registro interno que se llama IR normalmente, Instruction Register o registro de instrucción. Ese registro existe en todas las arquitecturas, puede tener variantes o puede ser más de uno. pero no es visible al programador, ni siquiera parcialmente visible. O sea, uno sabe que está, pero no tiene forma de acceder a él, ni directa ni indirectamente. ¿OK? ¿Preguntas? Se entendió el ciclo de instrucción porque es muy importante que este concepto lo tengan claro porque si no lo que viene a continuación no van a poder seguirlo.

O sea, en definitiva, la unidad de control es una máquina secuencial responsable de ejecutar en secuencia esas cinco actividades. Vamos a ver que esas cinco actividades pueden implicar muchas cosas. Pero se clasifican en el Fetch, Decode, Read, Execute y Write. Como adelantamos, esto es un ciclo de instrucción posible. No es el único. Hay ciclo de instrucción de cuatro etapas, hay ciclo de instrucción de siete etapas, de diez etapas, o sea, tareas. Porque depende de qué granularidad uno le establece. abra en las tareas que tiene que hacer la unidad de control para poder, digamos, tener más o menos etapas.

Bueno, entonces, si no hay preguntas sobre este punto...

## 01:06:15 – 01:10:13

Vamos a ver un ejemplo de cómo se organiza internamente, o sea, cómo se construye una CPU, qué elementos de hardware dispone y en definitiva qué es lo que determina o qué es lo que debe hacer la unidad de control para que las instrucciones se ejecuten. Nosotros vamos a usar Nosotros vamos a usar el diseño MIG-1 de la arquitectura interna, la organización de CPU MIG-1, que es una arquitectura y una organización, digamos, didáctica de enseñanza propuesta por Andrew Tannenbaum.

que es el autor de uno de los libros que mencionamos, son referencia del curso. Creo que se llama Arquitectura de Computadores, de Andrew Tannenbaum. En particular, para confundir un poco, Tannenbaum cambió su diseño a partir de la edición cuarta del libro. Hasta la edición tercera tenía un MIG-1 hecho de una manera, a partir de la edición cuarta tiene un MIG-1 hecho de otra. Nosotros nos mantuvimos en el MIG-1 de la tercera edición, con lo cual si van a buscar la bibliografía tengan cuidado con ese detalle porque si no, no van a entender nada. En las notas, o sea, lo que está tomado en las notas del curso corresponde, como decía, a la tercera edición del libro.

La MIC-1 pre-Java, digamos. Después se hizo una máquina que ejecuta Java, algo por el estilo. Es un poquito más entreverada y por eso preferimos mantenernos en la MIG 1 original, que ilustra mejor los conceptos que queremos mostrar aquí en este curso. Entonces, dicho esto, vamos a hacer un dibujito que está en las notas. No es sencillo. No voy a dejar espacio. 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, Gracias.

Gracias.

## 01:12:26 – 01:17:26

Gracias. Gracias. Gracias. Gracias. Gracias. 22 minutos. bueno, a ver, peguemos un poquito el dibujo El dibujo de este procesador MIC-1

## 01:17:31 – 01:22:31

incluye en este diagrama solamente lo que tiene que ver con los recursos de registros, banco de registros y la ALU. No está dibujada la unidad de control, o sea, lo único que hay de control son las señales de control, lo que tiene que... manipular la unidad de control para lograr hacer las cosas. Ahora vamos a ver qué es eso. Primero, tiene un banco de registros formado por todos estos registros. El PC es el program counter. El AC es el acumulador. Viene de la época de Von Neumann. El SP es el stack pointer.

La arquitectura MIC-1 usa stack. Que quiere decir que tiene por hardware implementada operaciones que implementan, valga la redundancia, un stack en memoria. ¿Cuáles son las operaciones básicas de un stack? Push y pop. Bueno, eso está implementado en la arquitectura de MIG-1 y por tanto tiene un registro que básicamente lo que hace es apuntar al tope del stack. Después tiene dos registros de instrucciones. Tiene el IR y el TIR. El TIR es el temporal IR.

Porque por la forma que hace la decodificación de esta arquitectura, necesita tener dos registros de instrucción. Luego tiene algunos registros, hay tres registros anticuriosos. El registro 0, el registro más 1 y el registro menos 1. El registro 0 contiene siempre 0. Siempre está en 0. Y por más que me intente escribir, no logro cambiar el valor 0. Al igual que el 0, el registro más 1 tiene el 1. Tiene la codificación binaria del 1. Y el registro menos 1 tiene la codificación en complemento a 2 del menos 1. O sea, son constantes más que registros.

Sin embargo, son direccionables como parte del banco de registros para poder utilizarlos en instrucciones. ¿Para qué piensan ustedes que podría ser útil contar con un registro que valga siempre 0? ¿Y un registro que valga 1 o menos 1? Piensen que no todas las instrucciones son ad... O sea, suma, resta, and, or, todas esas. Hay otras instrucciones que pueden ayudar en algunos casos, por ejemplo, una instrucción que se llama el clear. Y esa instrucción clear, ¿qué haría en esta arquitectura? Borraría el contenido del registro que yo diga, en particular el acumulador que es el registro visible.

Por ejemplo... Podríamos tener una instrucción INC de incrementar que incremente en 1 el valor de registro. O una instrucción DEC de decrementar que decremente en 1 el valor de registro. Entonces, ¿para qué serían útiles estos valores guardados aparentemente? Y van a ser útiles para implementar fácilmente esas instrucciones. ¿OK? Bien, después el AMASK y el SMASK también son dos registros que lo tienen constantes. Esas constantes tienen que ver con la decodificación de las instrucciones, tienen que ver con los operandos inmediatos y tienen que ver con las direcciones, los modos de excedimiento directos para poder quitar, digamos, del código de la instrucción las direcciones.

Y finalmente los registros A, B, C, D, E, F, son seis registros, son internos. Uno cuando los ve por primera vez dice, ah, esos son registros para usar.

## 01:22:31 – 01:27:30

No. El programador no puede usarlos, son registros internos de CPU. Esos no son los únicos registros internos de CPU. Hay por lo menos... Dos más y un par que vamos a comentar específicamente. Estos son muy importantes. Uno es el MAR y otro es el MBR. El MAR es el Memory Address Register. Registro dirección de memoria. Dado que acceder a la memoria puede llevar varios ciclos de reloj. y durante todos esos ciclos de reloj yo debo mantener la dirección fija, la que quiero acceder, este registro logra ese efecto.

Yo cuando de alguna forma logro colocar acá, escribir una dirección, luego puedo seguir trabajando acá, en todo el resto, que la dirección va a aparecer en forma permanente en el bus de direcciones, en la conexión con la memoria, por más que el resto del circuito, el resto de la CPU cambie. Es la forma de mantener fija la dirección de memoria. Y el MBR cumple una función parecida para el bus de datos. Ya sea en la escritura de memoria, que cumple la misma función que el MAR, almacena en forma permanente hasta que se complete la operación en la memoria, el valor que quiero escribir, o cuando leo de memoria, lo traigo a SMBR para que quede disponible para el resto de CPU, sin necesidad de tener que leerlo cada vez de la memoria.

Durante todo el ciclo de la instrucción, lo que continúe trabajando en la instrucción, está disponible el dato en el MBR. Después hay otros dos registros que se llaman ALH y VLH. En realidad el ALH y el VLH existen en el diseño interno del MIC-1, en la organización del MIC-1, del CPU MIC-1, Por razones estrictamente vinculadas al tipo de flip-flops que usó Talenbaum en su diseño. Usó flip-flops asincrónicos. O sea, sin reloj. Y por tanto, tuvo que sincronizar en un momento para poder mantener el sincronismo de toda CPU. Y lo sincroniza en el ALH y en el VLH.

Si usábamos freeflops sincrónicos para implementar el banco de registros, el ALH y el VLH serían innecesarios, ya estarían sincronizados. El ALH y el VLH son una consecuencia del tipo de registros que eligió en el diseño Tannenbaum. Por razones de ser fieles al diseño original de Tannenbaum, los mantenemos en el esquema, pero en realidad no son necesarios. Si usamos freeflops sincrónicos, sincrónicos, por flanco, en el caso del banco de registros. Finalmente, el AMUX es un multiplexor, que a la salida del multiplexor coloca lo que viene de esta conexión llamada bus A, o sea, a través de la LATCH, o lo que viene del MBR. Y presenta la elección de una de esas dos fuentes de Operando A, una de las operandos de la ALU.

El otro operando viene del VLH, del bus B. La ALU de Tannenbaum hace cuatro operaciones. Hace A más B. Hace A and B. Hace, digamos, A es este, ¿no? A y este es B. Operando A, operando B. A más B. a, and, b, not a, y identidad a, igual a. Son esas cuatro operaciones. Pregunta.

¿Les parece que la CPU de MIC 1 de Talamon funciona? O sea, ¿puede escribir programas reales? Sí, ¿por qué?

## 01:27:33 – 01:32:37

Sí, es completo. Tiene el AND y tiene el NOT A. O sea, con el NOT A y el AND tenés el NAND. Y dijimos que el NAND es lógicamente completo. Será muy complicada para escribir cosas, pero se puede. O sea, estamos teóricamente a salvo. Bien. Bien. El diseño de Tannenbaum explicita el llamado shifter. El shifter es una pieza de hardware que o mueve un bit a la izquierda, lo que le viene del ALU, o lo mueve a la derecha o no lo mueve.

En muchos diseños de ALU, el shifter se coloca dentro de la ALU y es parte de las operaciones que hace la ALU. Por algún motivo, posiblemente didáctico, el diseño de Tannenbaum lo deja afuera. Lo pone explícito afuera el shifter. ¿Y qué son todas estas cosas que están acá? L0, L1... X0, F0, F1, S0, S1, M0, M1, M2, M3 y todas estas que son A0, A1, A2, A3, B0, B1, B2, B3, C0, C1, C2, C3 y ANC. Todas esas más RD y WR, Read y Write, son señales de control. Por ejemplo... S0 y S1 le dicen al shifter qué hacer.

O corro a la derecha, o corro a la izquierda, o no corro. F0 y F1 le dicen al ALU qué hacer. O suma. O el AND, o el NOT, o la identidad. X0 le dice al MUX... que esta es la luz A si toma la entrada que viene del VR o toma la entrada que viene del latch A M0 activa el MAR para guardar la dirección que va a presentar el bus de direcciones M1, M2 y M3 es un poquito más complejo porque lo que tiene que determinar es si guardo en el MBR lo que viene de memoria o lo que viene de la salida del SHIFT y además tiene que decir cuándo lo guardo, o sea tiene que, hay veces que dicen, lo guardo ahora, lo guardo en tal sentido, para acá, para allá y lo guardo ahora.

Todas las señales A, B y C lo que hacen es determinar qué registro está conectado al bus A, qué registro está conectado al bus B y qué registro está conectado al bus C. Fíjense que el bus A y bus B son buses conectados a las salidas de los discos, mientras que el bus C es un bus conectado a la entrada de los discos. Los bits ABC, o sea las cuaternas de bits A, B y C, determinan las conexiones, o sea eligen tres discos. Uno está conectado, su salida está conectada al bus A, otro salida conectada al bus B y otro salida conectada al bus C. Y a su vez hay una señal adicional que se llama Enset Enabled Set.

Y lo que hace esta señal es decir que el bus C está activo. Quiere decir eso que en el flanco se va a inscribir en los tiflops correspondientes al registro seleccionado por los mitos. Bueno, el SN1 lo que hacen es lachear, o sea, activan estos registros, estos laches. Y finalmente, ¿qué son L y Z? L y Z son las flags, que entrega la AL como resultado de la atracción. La flag Z es 1 cuando el resultado es 0 y la flag N es

## 01:32:38 – 01:37:40

1 cuando el resultado es negativo. Son la bandera de negativo y la bandera de 0. Es una herramienta un poquito complicada. Lo tiene el Carver, el Overflop, pero bueno, se puede ver. Y ese cero hace uno, este cero hace uno, este cero hace uno, este cero hace uno, este cero hace uno, este cero hace uno, Todas las A, todas las B y la NC. Además de lo que ya explicamos que eran. ¿Qué son? ¿O qué tienen que ser para que eso funcione? Vamos a ver, vamos a razonar.

¿Qué efecto tienen todas esas señales? Hoy dije, son señales de control. ¿Qué hacen? Controlan cómo se conectan las cosas dentro de la salud. ¿No? El nombre señal de control, ¿no mencionaba? La unidad de control. Sí, la unidad de control. ¿Y qué es la unidad de control? Que tiene que encargar de manejar eso.

Exacto. Todas las señales de control son la salida de la unidad de control. ¿Por qué? Porque para poder ejecutar la instrucción, la unidad de control tiene que activar adecuadamente en cada instante del tiempo, en cada ciclo del reloj, 10 señales para poder hacer lo que la instrucción dice que hay que hacer. veamos en forma simplificada qué cosa debería dar la unidad de control para llevar adelante su tarea A ver. ¿Cómo hago un fecho?

¿Qué tengo que hacer para hacer un fecho? que tengo que hacer la pregunta es ¿qué valor 0 o 1 tiene que tener cada una de las señales de control para aludar a hacer un fecho? Soy Pedro López ¿Qué significa? ¿Qué significa? ¿Qué significa? ¿Qué significa? ¿Qué significa? ¿Qué significa?

## 01:37:40 – 01:42:40

¿Qué significa? Hoy cuando dijimos, ¿qué era hacer un fetch? ¿Qué era hacer un fetch? ¿Ya se olvidaron de algo? ¿Qué pasó? Sí, es ir a buscar expresiones de humor. ¿Y eso qué operación es? Leer la memoria Para leer la memoria Tengo que decir ¿Qué cosa? ¿Qué dirección quiero leer? ¿No? Entonces, hacer el page Como precisa es Leer la memoria En la dirección contenida ¿Dónde?

En el PC Claro, que es la dirección que se llama PC Proacto Entonces, lo que tengo que hacer es lograr leer la memoria en la dirección que está almacenada en el registro PC. Y a lectura de la memoria, ¿dónde tengo que guardarla? O sea, ¿dónde tengo que dejar en su casa lectura? En el registro IA. El equipo PC guarda en el registro IA. Perfecto. ¿Cómo hago eso? No se escucha. para poder leer la memoria en la dirección contenida en el PC.

Hay algo que tengo que hacer, sí o sí. Ese sistema, ¿qué dirección de memoria lee? La que esté dónde. En el MAC, en el MDR. Por tanto, para que lea la dirección contenida en el program counter, en el PC, ¿qué tengo que hacer? tengo que copiar el contenido del front counter en el macro si no, no va a funcionar eso es lo básico y como logro que se encargue en este registro el contenido del front counter yo tengo que activar m0 m0 m1 Lo activo.

Tengo que conectar el PC con el bus B. Tengo que conectar el PC con el bus B. ¿Por qué? Porque fíjense en que la única conexión de entrada al mar viene del latch B. Del bus B. Por lo tanto, tengo que conectar la salida del front down del bus B. Entonces... B3... B2, B1, B0 serán, por ejemplo, 0, 0, 0 si esta es la multiplicación que trabajamos. Acá estoy asumiendo que esta es la multiplicación. ¿De acuerdo? Bien, ¿qué más?

¿Nos alcanzó? para activar el VH si hice todo esto, en el siguiente efecto de reloj se va a cargar esto acá y va a estar la visión presentable y ahí, que más ¿Qué más tengo que hacer para devolver mi liga? ¿Eh? Sí, really right. En realidad, este really right se deducen de M1, M2 y M3 son lo mismo casi por lo cual si bien tengo que poner RD también tengo que poner M1, M2 y M3 para exarque tengo que activar el MBR y tengo que decirle que estoy leyendo desde

## 01:42:40 – 01:47:30

memoria no estoy jugando esto, estoy jugando esto entonces tengo que colocar M1, M2, M3, en lo que corresponda, importa, en lo que sea Para lograr qué? Para lograr lectura de memoria Esto es lectura de memoria Y esto en particular implica el PRD o el UNI Para decirles que hay un ritmo Si obviamos el problema de los ciclos, no es que demore la memoria en devolverme el valor, vamos a abstraernos de ella que me va a generar en definitiva ciclos de espera, son ciclos vacíos y no hago nada. ¿Qué más tengo que hacer ahora?

Dije que lo que leía de memoria, ¿dónde voy a guardar? El hierro. ¿Cómo guardo lo que leí de memoria en el hierro? Con el bus C. Con el bus C, sí. ¿Y cómo llego al bus C? ¿Qué? Desde la ALU. Hay una única forma de llegar al bus C. El bus C es la salida del hierro. Por tanto, para llegar a la serie de chifres tengo que pasar por la entrada del chifre y que la salida de la luz.

Y para llegar a la serie de la luz tengo que pasar por la entrada de la luz. Si ustedes tienen que elegir qué harían para que eso sea posible. ¿Qué es lo que tengo que guardar en el IR? ¿Lo que está dónde? La luz tiene que tener la función identidad. La tiene. Tengo que aplicar la función identidad. Entonces, ¿tengo que hacer qué? tengo que poner X0 para donde? vamos a poner que es 0, pero que estoy eligiendo? que más tengo que hacer?

tengo que poner F1 o F0 en 1 o 0, vamos a ver esto que es? identidad Tengo que poner S1, S0 en 00. ¿Esto qué es? No es el identidad. ¿Qué más tengo que hacer? Tengo que poner C3, C2, C1, C0 en 0000 para que se elija el bus C. ¿Y qué más tengo que hacer? Tengo que hacer enable C1 para que se active pronto.

C1. C4. C3. C4. Ah, ahí está la clasificación acá. Bueno, en realidad no sé cómo lo he puesto. Ahí lo he puesto, lo respondo. O sea, capaz que lo van a hacer más prolijos. O no recuerdo cuál es, no recuerdo. Bien, notemos que estas dos cosas dependiendo un poco de como sean los sintonismos y demás se puede hacer en un solo ciclo de reloj obviando el tema de la memoria o se tiene que hacer en un ciclo de reloj separado ¿está?

por definitiva con esto leo sobre el MBR con esto grabo el MBR en el IR ¿de acuerdo? ¿entendió?

## 01:47:54 – 01:52:52

Bien. ¿Y qué más tengo que hacer en la etapa de fecho? ¿Puedo hacer la etapa de fecho? Actualizar el programa. La arquitectura MIG-1 es una arquitectura de algo fijo. De instrucción. Y que... direcciona a palabra o mejor dicho ahí es muy rara esto porque todas las estructuras direccionan a byte pero aquí ninguno por lo menos el ejemplo que vamos a ver no vamos a suponer que direcciona a palabra una instrucción se codifica en una palabra tiene datos fijos y cada código binario de instrucción se codifica en una palabra Bien.

Entonces vamos a hacer el fetch. Una vez que logramos crear la instrucción, vamos a completar el fetch haciendo la actualización del modelo de instrucción. ¿Cómo se hace eso? Si dijimos que todas las instrucciones tienen cabello fijo y que tienen el formato de instrucción es de una palabra, ¿cuál es la dirección de la siguiente instrucción a ejecutarse? ¿Cómo hago para actualizar el criterio de instrucción, en este caso el llamado por ancauto? ¿Qué tengo que hacer? ¿Cuál es el largo de la palabra?

¿El largo de la instrucción? ¿El largo de la instrucción? Sí, ¿cuál es el largo de la instrucción? Definido. No, acabo de definirlo. Dije, la declaración 1 tiene largo de instrucción fijo y es igual a una palabra, largo, y dirección a palabra. O sea, la dirección, digamos, la mínima dirección posible de dirección a una palabra. Es 1. Entonces, ¿qué le pasa para actualizar el punto de destrucción al crowd counter? Sumarle 1.

¿Cómo hago para sumarle 1 al crowd counter? ¿Cómo hago para sumarle 1 al crowd counter? ¿Qué tengo que hacer básicamente? Tengo que presentarlo a la ANU, en un lugar, en uno de los operandos, el contenido del PRODUCT COUNTER, en otro operando tengo el contenido del CONTENT.SUM, decirle a la ANU que sume, decirle al SHIFTER que no haga nada, y conectar el bus C ¿a quién? al PRODUCT COUNTER y habilitar el bus C para que guarde el resultado entonces, ¿qué tengo que hacer?

me pusieron por ahí el PRODUCT COUNTER a la ¿viste? bien, entonces de vuelta a 3 a 2 a 1, a 0, lo pongo en 0 después de 3, de 2, de 1 y de 0 lo pongo en 0, 1, 2, 3, 4, 5, 6 0, 110 pongo el de 0 igual al de 1, igual a 1 para activar los caches el X0 ¿en que lo pongo? en 1 para que sea A después pongo F1, F0, F00 a medida de lo que sea A más B después pongo S1, S0 en ZZ que es identidad y A Después pongo C3, C2, C1, C0 en 0

## 01:52:55 – 01:57:59

para que sea el run out del destino y el negro en C en 1 para activar el buceo. también tenia que poner el M0 en 0 y donde corresponda el de los M1 y M3 en 0 para que no haga nada ni el MAR ni el ERROR para que eso me lleve a memoria, para que sea algo interno totalmente no es lo que hiciste pero veamos, todo lo demás va inactivo ¿ok? Refíjense, en un ciclo de reloj, le digo a la memoria y la traigo al MBR, en el siguiente ciclo de reloj, copio el MBR al IR y en el siguiente ciclo de reloj, actualizo, sumándole 1 y lo levantamos. Ya completé el ejercicio. Bien, pensemos un minuto, ¿cómo haríamos el de Cobos?

O sea, ¿qué alternativas tenemos para hacer el de Cobos? ¿Cómo haríamos el de Cobos? Ya cumplí el fech, una vez cumplido el fech tengo en el IR la instrucción y como dijimos que el formato de instrucción MI1 tiene como largo del código de instrucción al largo de palabra toda la instrucción está contenida en el registro IR ¿Puedo hablar? ¿Puedo hablar? ¿Puedo hablar?

¿Puedo hablar? ¿Puedo hablar? ¿Qué es lo que hicimos? Leímos la instrucción que tiene tamaño una palabra y lo guardamos en el registro IR que tiene tamaño una palabra. Lo registro tiene nuevamente el tamaño de la palabra. Y ahora, ¿qué hacemos? ¿Qué? Sí, sí, pero ahora Tenemos que decodificar ¿Qué?

Sí, es así Pero vamos a pensar un momento en abstracto O sea, vamos a pensar abstracto ¿Qué es lo que necesitamos hacer? O sea, decodificar... Y finalmente tendría que definir qué señales manejo en el radio para lograr hacer el radio en la dirección correcta. Todo eso, o sea, todo esto, es dependiente del código. En realidad, es dependiente del código final que codifica la instrucción.

## 01:57:59 – 02:03:00

¿Ok? Entonces, si ustedes fueran a hacer un diseño así, en medio, llamémosle, sin analizar demasiado, ¿qué dirían ustedes que debería ser el código de unidad de discusión, ¿qué debería ser de unidad de control? O una forma de resolver este problema, una forma de definir la salida de unidad de control dependiendo de la instrucción que estoy discutiendo. Para hacer eso, ¿qué tiene que ser El código ideario de la instrucción debe abrir el control. Para que pueda decidir su comportamiento. Muy fácil la respuesta. Entrar, entrar.

Entrar es una clase secuencial. ¿Qué influye esto en la clase secuencial? Su estado de entrada. Si yo quiero cambiar el comportamiento de las siguientes etapas, real, by, internet, etc. Yo la primera forma de escalar el problema sería colocar los bits del cierre conectados a la entrada de la ventana de control. Y no hay control en función de cuál es el software, va a pasar por estos estados, cosas, y va a hacer o no el RIF en función de la entrada, en función de las indicaciones, el código binario, etc. Va a ser tal o cual el sitio en función de ese código binario, y va a ser o no la etapa de on-ride con tal o cual dirección de la entrada.

entonces yo conecto el registro de instrucciones, el diálogo, conecto a la línea de control como entrada, yo puedo modificar el comportamiento de esa máquina secuencial de la línea de control y que va a manejar distintas salidas, va a controlar distintos componentes internos de la CPU para el reglamento. ¿Qué es el diseño masivo? No es el que eligió Darwin. Y no es que quiera hacer diseño por una razón sencilla. Porque la vaina que se logra hacer así es compleja. Porque hay muchos filtros de entrada. El otro punto es el diseño masivo.

Que es decodificar usando la área. una cosa bastante integral que nosotros no vamos a ver en el curso pero si ustedes quieren vayan al libro y van a ver como es que comienza a leer comienza a leer la instrucción la copia del TIR para poder manipularla y después va haciendo desplazamientos de la instrucción y preguntando si el bit más significativo es 1. ¿Cómo sabe si el bit más significativo es 1?

¿Cómo sabe si el bit más significativo es 1 o 0? No, más fácil la 1. Simplemente haciendo pasar por la A, la identidad, si me vale 1, que me vale 1, si me vale 0, que me vale 0. Entonces, hace una especie de decodificación paso a paso, donde va averiguando. Primero, se explica que es más significativo que eso, dice, bueno, ya se pagó la mitad de instrucciones de la otra mitad de instrucciones. después shifteo y me fijo el siguiente bit, y así voy por mi partición hasta llegar a la instrucción que hice. Normalmente los códigos binarios de instrucciones o de instrucciones tienen en la parte más alta el código correspondiente a la operación que hay que hacer.

y si no asume una resta, no va a dar nada. Entonces, con este sistema de descodificación por su partición, se va fijando en el valor que está ahí, hasta la hora de terminar la operación. Y después recurre al IRC para...

## 02:03:00 – 02:07:56

despejarlos obrando las direcciones y para eso usan las máscaras que decimos nosotros. Son máscaras de dirección y máscaras de lado. Entonces nuevamente pasa el IR por la ANU, le hace un ANU con la máscara, que es el más que tiene la dirección, o tiene la obrando. Y lo guarda en un registro de medio y así sucede. es una maquinita bien simple la que usa TANI MAP porque justamente es algo que ya no vamos a ver en el día de hoy y es porque en realidad la máquina que implementa TANI MAP es una máquina micro programada o sea del diseño lógica cambiada o diseño máquina micro programada hasta que uno elige construir una máquina micro programada.

Entonces, volviendo al concepto de lógica cambiada versus lógica micro programada, acá queda un poco más claro cómo son las repercusiones de uno u otro caso. Si yo fuera a hacer un diseño de máquina lógica estableada, de medida de control estableada, ¿qué tendría que hacer? Tendría que hacer un diagrama de estados. Que los primeros tres estados serían básicamente estos. Serían siempre el mismo, ¿no? Porque el FED es igual para todas las funciones. Desde el estado inicial, el estado siguiente, el estado siguiente. Y después, y la gama de estados se abriría en tantas ramas como instrucciones distintas que hubiera para hacer y eventualmente en función de los de tramas adicionales, por supuesto que pasarían cada vez que hice la primera etapa del DECO tendrán que ver el tipo de diseñamiento, si es imperial, si es directo, etc. para hacer el RIG o no hacerlo, etc. tendrían inmensa maquina de escabos con varias decenas de escabos que lo que harían sería aplicar la defensa de la política, que es lo que están todos considerando los estados más las entradas que serían los valores de los bits del código binario que representa la instrucción y que afecten en cada etapa de la máquina de estados, con todo eso habría una inmensa tabla de estados y pasaría, bueno, en la modificación, claro acá, llegaría a construir un circuito secuencial cuyas salidas serían todas acciones de control y cuyas entradas serían los bits del hierro.

Y esa máquina diseñada para ejecutar las instrucciones de la máquina que hemos definido, se funcionaría y sería la misma capacidad. Pero como dijimos hoy, el problema que tendría ese diseño, es que si yo cambio una instrucción, agrego una instrucción, o quito una instrucción, esa máquina tengo que cambiar de todo, tengo que diseñarla de nuevo, hacer el diagrama de estado de nuevo, la tabla de estado de nuevo, la tabla de precisión, la calificación, la tabla de verdad, a la gente que pensó la microprogramación se le ocurrió algo que puede resultar bastante evidente si uno mira lo que se tiene que hacer ¿qué se tiene que hacer?

en definitiva yo tengo un conjunto de acá tengo 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24 señales de controlado

## 02:08:03 – 02:12:14

tengo 24 señales para controlar esto es darle un valor a esas 24 señales, 0 o 1. Esto, como vuelve a tener que ver regálico, es darle valor a esas 24 señales, 0 o 1. Esto que es el actualizar esta carta, es asignarle un valor a esas 24 señales. Hacer de coach, a saber ¿Qué tengo que hacer? Va a ser también mover tapas y así en algo, cero segundos, a todo momento. Entonces, alguien se me ocurrió que por quizás 24 señales, me había conseguido una instrucción. una instrucción muy elemental, la instrucción ya dice lo que tengo que hacer simplemente tengo que poner los valores de las esquemas y si además en 8 bits digo cuál es la next cuando digo la próxima me refiero a la próxima instrucción de tipo que son las microinstrucciones.

Entonces, yo podría diseñar una máquina secuencial más chiquita que vaya ejecutando estas dos etapas, estas dos instrucciones. que es básicamente colocar este valor, este valor de 0 segundos en la 24, o sea, en el control de salida, y a continuación pasar a ejecutar la discusión que es indicada en los últimos 8 minutos. ¿Cuántas instituciones distintas tendrían en ese caso? Tendrían 276 instituciones posibles, distintas. No, no distintas. Tendrían 276 instituciones en un programa. O en todos los programas posibles de micro programación. Justamente esta es la idea que implementa Daemon.

Que implementa micro programación. ¿Para qué? Para que la máquina de control sea más simple y sea más genérica. Yo modificando el microprograma puedo implementar instrucciones distintas, puedo modificar rápidamente. ¿Dónde se almacena el microprograma? Se almacena en la ROM, que está metida dentro de la máquina de control. Para cambiar el comportamiento en el control y cambiar en definitiva cómo se ejecutan instrucciones, quitando además de instrucciones, no tengo que rediseñar la unidad de control como un mato de la gestión inicial global. Tengo que modificar la unidad de control.

Es mucho más fácil el diseño que diseñar toda una unidad de control. O sea, no es eficiente, por lo que dijimos en la sesión anterior. Recuerden que el viernes, al final de la clase de teórico, se hace la presentación de la tarea y se hace un tutorial sobre la herramienta del software de diseño de los circuitos. Recuerden que el viernes, el viernes de noche, va a quedar publicada la tarea para que la estén leyendo y se pueda llevar a cabo la presentación.
