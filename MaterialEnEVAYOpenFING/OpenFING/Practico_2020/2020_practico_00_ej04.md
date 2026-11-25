---
id: "T01_2020_practico_00_ej04"
curso: "Arquitectura de Computadoras"
categoria: "por_tema"
tema_codigo: "T01"
tema: "Fundamentos, arquitectura y sistemas de numeración"
tipo: "practico_2020"
anio: 2020
numero: 1
titulo: "Práctico 0, ejercicio 4 — Conversión de bases"
anuncio_docente_2020: "Práctico 0, ejercicio 4"
duracion: "00:57:19"
fragmentos: 12
subtitulos: 796
palabras: 5856
fuente_vtt: "OpenFING/Practico_2020/vtt_originales/2020_practico_00_ej04.vtt"
archivo_jsonl: "OpenFING/Practico_2020/2020_practico_00_ej04_fragmentos.jsonl"
---

# Práctico 0, ejercicio 4 — Conversión de bases (OpenFING 2020)

- **Tema:** T01 — Fundamentos, arquitectura y sistemas de numeración
- **Tipo:** Clase práctica (2020) | **Año:** 2020 | **Duración:** `00:57:19` | **Fragmentos:** 12 | **Palabras:** 5856
- **VTT original:** `OpenFING/Practico_2020/vtt_originales/2020_practico_00_ej04.vtt` | **JSONL RAG:** `OpenFING/Practico_2020/2020_practico_00_ej04_fragmentos.jsonl`

> **Ejercicio:** numeración de la letra 2023 (Práctico 0, ejercicio 4). En el video el docente lo anuncia como "Práctico 0, ejercicio 4" (numeración del curso 2020). Ver [`README_ejercicios.md`](README_ejercicios.md).


> **Nota para agentes de IA:** Transcripción automática depurada en párrafos sin invención ni corrección académica del texto hablado. Contrastar términos técnicos contra `02_Apuntes_Teoricos/` y citar `id` + marca temporal.

## Índice de bloques (5 min)

| Bloque | Rango | Palabras | Inicio texto |
|---:|---|---:|---|
| `p001` | `00:00:01 – 00:05:00` | 517 | Bienvenidos al práctico del curso de Arquitectura de Computadoras. El prime... |
| `p002` | `00:05:01 – 00:10:02` | 442 | como la base por un número n2 más a1. Y de esta manera, mediante divisiones... |
| `p003` | `00:10:02 – 00:15:03` | 584 | nf, me queda a menos 1, este b a la menos 1 lo multiplico por b, me queda 1... |
| `p004` | `00:15:03 – 00:20:05` | 613 | en base 2. Lo cual es verificable a través del método del polinomio caracte... |
| `p005` | `00:20:06 – 00:25:07` | 594 | Simplemente obtengo la representación del número 11.25 en base 10 como b.4 ... |
| `p006` | `00:25:08 – 00:30:10` | 524 | más 512 y esto que está aquí es 2 a la 10 más 2 a la 9. Entonces puedo hace... |
| `p007` | `00:30:11 – 00:35:14` | 507 | Lo podemos expresar así y sabemos que la expresión aquí no termina, sino qu... |
| `p008` | `00:35:14 – 00:40:12` | 536 | decimales. Número razonable. ¿Podría ser 10? Sí, podría ser 10. Decidí hace... |
| `p009` | `00:40:14 – 00:45:17` | 452 | Este número que está aquí también es un dígito. A es 10, B es 11, C es 12. ... |
| `p010` | `00:45:17 – 00:50:19` | 394 | Disculpen. 128. Por 2, 0.0256. Ya nos sirve para ir repasando las potencias... |
| `p011` | `00:50:20 – 00:55:24` | 491 | aquí. Es 65.536. 6.5536. Ahí aparece el primer dígito diferente de 0 en la ... |
| `p012` | `00:55:24 – 00:57:19` | 202 | a base 16. Esto es bastante fácil. El 10 en base 10 es un dígito en el sist... |

---
## 00:00:01 – 00:05:00

Bienvenidos al práctico del curso de Arquitectura de Computadoras. El primer práctico es sobre el tema sistema de numeración y la idea es que puedan adquirir ciertos fundamentos básicos que van a ser necesarios para el desarrollo de otros conceptos un poco más complejos a lo largo del curso. En este práctico, el ejercicio que se desarrollará en el pizarrón, se trabajará en la clase, es el ejercicio 4, que es el que voy a pasar a realizar a continuación. Bueno, el concepto fundamental de este práctico es trabajar con sistemas de numeración con una determinada base. Y del material teórico pueden recordar que en un sistema de numeración con base B, cualquier número n se puede expresar mediante el polinomio característico de la siguiente manera.

Es un polinomio que permite expresar el número en una descomposición de las potencias de esa base que es la base del sistema de numeración. Los valores a sub i son los dígitos del sistema Y se cumple que los dígitos siempre son menores que la base y siempre son mayor o igual que cero. Entonces, entendiendo este concepto, los ejercicios de este práctico se realizan de forma bastante simple porque básicamente lo que plantean es la conversión de base de un conjunto de números, algunos de los cuales tendrán solamente parte entera Y otros de los cuales tendrán partes fraccionarias. En esta expresión que yo presenté aquí, si nos fijamos, esta de aquí sería la parte entera. Y esta de aquí son las potencias con exponente negativo y la parte fraccionaria.

El método del polinomio característico sirve tanto para la parte entera como para la parte fraccionaria pero vamos a ver que hay diferentes algoritmos prácticos para resolver los cambios de base cuando se trabaja con parte entera o con parte fraccionaria. Entonces el práctico trabaja con el modelo de conversión de base Como les expresé recién, cuando se trabaja con un número entero o con la parte entera de un número compuesto, que tiene parte entera y parte fraccionaria, siempre se puede aplicar, como dije hoy, el método del polinomio característico. En ese caso será necesario descomponer el número de acuerdo a esta expresión, tomando en cuenta las potencias sucesivas de la base. Por ejemplo, si quiero expresar el número 8 en la base binaria, en el sistema de numeración binario, el número 8 decimal en el sistema binario, lo que voy a tener que realizar es darme cuenta que 8 ya es una potencia de la base en este caso, y expresar la formulación de acuerdo al polinomio característico.

que será simplemente el valor 1 multiplicado por b a la 3 y el resto de los valores 0. Ese método funciona siempre, pero para números simples puede funcionar y ser práctico, pero para números complejos existe el método de las divisiones sucesivas. El método está explicado en el teórico del curso pero básicamente toma en cuenta que el número n que está expresado allá arriba se puede expresar como la base por un número n1 más el valor de a0.

Ese n1 va también a poder ser expresado

## 00:05:01 – 00:10:02

como la base por un número n2 más a1. Y de esta manera, mediante divisiones sucesivas, puedo ir obteniendo los dígitos correspondientes a la expresión en el polinomio característico, que van a ser los resultados del cambio de base. Este método sigue hasta un cierto valor, nn-1, que será igual a b por nn más an. Y bueno, se detiene cuando nn es menor que b. O sea que la división da cociente 0.

Y todo esto lo presento para poder resolver el primero de los problemas que se plantea en el ejercicio 4 del práctico. que es convertir el número decimal 10.25 al sistema de base 2. En base 10 a base 2. Este número tiene una parte entera y una parte fraccionaria por lo cual vamos a aplicar para la parte entera este método y para la parte fraccionaria el método de las multiplicaciones sucesivas que explicaré cuando resuelva la parte fraccionaria. Entonces parte entera 11 tomo el número 11 y lo voy dividiendo entre los valores de la base.

entre la base, que es 2. Bueno, 11 dividido 2 da 5, el resto da 1. Este es el número n1 que tengo que continuar dividiendo. 5 dividido 2 da 2, el resto da 1. 2 dividido 2 da 1, el resto da 0. 1 dividido 2 Da 0 y el resto da 1.

Y aquí me detengo porque he llegado a la división de cociente 0 o a un número nn que es menor que la base. Y la expresión de ese número que quería convertir en el sistema binario en este caso, la conversión de base 2, se obtiene de esta manera. 1 0, 1, 1. Contemplando los restos de las divisiones en orden inverso. Porque aquí, como pueden ver, están en orden inverso. Este es el a sub n, el que sigue es el a sub n menos 1 y así sucesivamente hasta el a sub 0. Entonces, cuando convierto el 11 en base 10, obtengo el 10, el 1, 0, 1, 1 en base 2.

Ahora vamos a convertir la parte fraccionaria para la cual también tenemos dos métodos el polinomio característico como les dije siempre funciona y el B es el método de las multiplicaciones sucesivas. Este método lo tienen fundamentado también en el teórico pero básicamente su fundamento es que tengo un número fraccionario NF que lo puedo expresar como a-1 por b-1 más a-2 por b-2 más a-m por b-m, la parte fraccionaria de un cierto número, simplemente los componentes del polinomio característico que tienen exponente negativo. ¿Sí?

Bueno, y puedo realizar la fundamentación de multiplicar por la base y tener b por

## 00:10:02 – 00:15:03

nf, me queda a menos 1, este b a la menos 1 lo multiplico por b, me queda 1, más a menos 2 por b a la menos 1, más a menos m por b a la menos m más 1. Entonces ahí puedo obtener el primer dígito de la parte fraccionaria del número expresado en la nueva base. Luego tendría que continuar con este número que está aquí. Puedo plantear b por nf menos a menos 1, que es esto que está aquí, multiplicado por b, me queda a menos 2, Esto era b menos 1, multiplico por b, me queda 1, más a menos 3, por b a la menos 1, más a menos m, por b a la menos m más 1.

Y ahí voy obteniendo también el nuevo dígito. Con la primera multiplicación obtenía el primer dígito, con la segunda multiplicación obtengo el segundo dígito. Y así sucesivamente. ¿Sí? Bueno, vamos a ver luego bien cuándo hay que detener este método. Ya lo vieron en el teórico también, pero en alguno de los ejercicios que vamos a plantear hoy va a ser necesario aplicar alguno de estos métodos de tensión. Obviamente que un método de tensión trivial es si esto es cero. Si en algún momento llego a cero, detengo. Me detengo porque el número tiene una expresión exacta en ese sistema de representación.

Y bueno, luego vamos a aplicar diferentes criterios en los diferentes ejercicios para detener cuando el número es periódico, cuando se alcanza un cierto número de dígitos que puede estar expresado en la letra del problema o cuando se llega a un cierto límite de la representación del sistema de punto flotante que se está considerando. Pero bueno, vamos a terminar de resolver el ejercicio este que planteaba convertir 11.25 en base 10 a base 2. ¿Sí? y bueno lo que vamos a hacer es simplemente convertir la parte fraccionaria. La parte fraccionaria es 0.25 lo multiplico por 2 obtengo 0.50 le resto el dígito, este ya va a ser el primer dígito del número convertido 0.50 lo multiplico por 2 y me queda 1.00.

Y aquí encontré, el siguiente sería 0.00 porque recuerden que tengo que restar el dígito. Este es el primer dígito, este es a-1 y este que está aquí es a-2. Si yo siguiera repitiendo el método, obviamente como llegué a 0, por más que lo multiplique por 2, voy a seguir teniendo 0. Entonces aquí el número es exactamente representable en el sistema de numeración de base 2 con los dígitos 0 y 1 en su parte fraccionaria.

Así que parte fraccionaria 0.25 en base 10 es igual 0.01 en base 2. Y esa es la resolución. Bueno, aquí lo puse en rojo. Aquí lo puedo poner en rojo también. 0.01 en base 2. Simplemente combinando la parte entera y la parte fraccionaria, tengo que 11.25 en base 10 se expresa como 1.011.01 en base 2.

Y esa es la resolución de este problema, de la parte A de este problema. Bueno, yo hice toda la expresión en este caso, por ser el primero, pero luego vamos a utilizar estos algoritmos que se supone que ya deberían, de los conceptos que se presentaron en el teórico y de este pequeño repaso que hice aquí, manejarlos de forma razonablemente fácil, porque son sencillos. Un comentario que podemos hacer sobre la parte fraccionaria. Observen aquí que la expresión del 0.25 resulta ser 0.01. Queda un poco desprolijo al... Voy a escribir nuevamente. 0.01

## 00:15:03 – 00:20:05

en base 2. Lo cual es verificable a través del método del polinomio característico. Porque esto significa que es... 0 más 0 por 2 a la menos 1, que es 1 medio, más 1 por 2 a la menos 2, que es 1 cuarto. ¿Sí? Quiere decir que este número es 1 cuarto y este número de aquí es 1 cuarto de la unidad. Simplemente están expresados en diferentes bases. Simplemente una confirmación de que ambos métodos funcionan de manera exacta en este caso, que el número puede ser expresado con un número finito de cifras, en este caso solamente dos en la parte fraccionaria.

Bueno, de nuevo, no voy a hacer todo este desarrollo para los siguientes ejercicios, simplemente para darle un poquito de contexto, que además son preguntas que están también como preguntas teóricas al inicio del práctico. Esta era la parte A. del ejercicio porque la parte B pedía convertir el mismo número 11.25 en base 10 a base 16. Y bueno, este método funciona para cualquier base. Yo puedo trabajar aquí con base 16, puedo trabajar con base 3, la que quiera. Entonces podría repetir toda la metodología utilizando el número 16 como base y haciendo las divisiones sucesivas y haciendo el método de las multiplicaciones sucesivas para la parte fraccionaria.

Pero un resultado que tienen del teórico es que cuando tengo la expresión en una determinada base y la base a la cual quiero convertir es un exponente de esa base, simplemente puedo agrupar los valores, los dígitos en esa base y tomarlos en cuenta para la representación del número en la base convertida. Entonces puedo tomar el número 1011.01 que está en base 2 e identificar estos 4 bits, 4 dígitos, son bits porque son valores binarios, pero estos 4 dígitos como un valor del sistema de numeración que tiene base 16. Recuerden que el sistema de numeración que tiene base 16 tiene dígitos entre 0 Y 15, que es el menor número entero, mayor que 16. 15 en el sistema decimal.

En el sistema de base 16 llevan un número especial, un nombre especial, que son A, B, C, D, E y F. Y precisamente este número que está aquí, que se corresponde con el 11 decimal, es el que se representa con B en la base 16. Entonces haciendo uso de la representación que ya tenía para la parte entera del número en el sistema de representación de base 2 puedo directamente convertirlo a base 16. El método de divisiones sucesivas daría exactamente lo mismo porque sería dividir 11 entre 16, ver que eso da 0 y que el resto en el sistema de representación de base 16 es el número 11 decimal que es el dígito b. Entonces automáticamente puedo identificar la parte entera como B. Ahora, con la parte fraccionaria se plantea un inconveniente.

Todo esto lo pude hacer porque 16 es 2 a la 4. Entonces agrupo de a 4 dígitos. Perdón que no lo dije antes, pero cuando fundamenté el agrupamiento no expliqué por qué agrupaba de A4. Y este es el motivo. Aquí también necesito agrupar de A4. Entonces, lo único que tengo que considerar es que necesito cuatro dígitos en la parte fraccionaria. Para eso tengo que completar este número. Esto es idéntico a 1011.0100 en base 2.

Lo único que hice fue poner dos ceros en la parte derecha después de la coma, eso no afecta al valor del número. Y ahí sí puedo identificar este número que tiene cuatro posiciones, que tiene cuatro dígitos, como un número del sistema de numeración de base 16, que es el 4. Entonces tengo la parte entera y la parte fraccionaria.

## 00:20:06 – 00:25:07

Simplemente obtengo la representación del número 11.25 en base 10 como b.4 en base 16. Para la parte fraccionaria podría también haber aplicado el método de las multiplicaciones sucesivas. Les queda como ejemplo o ejercicio verificar lo que efectivamente da ese valor. Eso es lo que planteaba en la parte A del ejercicio 4 de este práctico 0. Hacer una conversión de base de este número decimal a base 2 y a base 16. Hacemos una pequeña pausa aquí para pasar al siguiente ítem del ejercicio, la parte B.

Voy a borrar la parte de esto teórico, este fundamento teórico. Ustedes en el video lo tienen, pueden ir para atrás si quieren verlo. Voy a borrar el fundamento teórico. Ya nos queda en la cabeza un poco el polinomio característico. Ya recordamos el método de las divisiones sucesivas para la parte entera. Ya recordamos el método de las multiplicaciones sucesivas para la parte fraccionaria. Y vamos a pasar a la parte B del ejercicio. La parte B del ejercicio pide nuevamente convertir 16.16... Ya le puse A y B y no era A y B, era A.1, disculpen. y a punto dos. Entonces esto es B punto uno dieciséis dieciséis en base diez a base dos.

Aquí puedo aplicar el método de las divisiones sucesivas para encontrar que este número tiene una representación exacta porque es una potencia de dos que yo ya lo expresé allá abajo. Entonces, puedo hacer el método de las divisiones sucesivas o puedo intentar recordar al menos las más simples de las potencias de 2. ¿Sí? Y bueno, puedo hacer una pequeña lista que va a ser útil. La voy a dejar por aquí. A ver si me ven. Sí, ahí me ven. Disculpen.

2 a la 0 es 1. 2 a la 1 es 2. 2 a la 2 es 4. 2 a la 3 es 8. Hasta ahora muy fácil. 2 a la 4 es 16, que es el número que estamos buscando. Pero voy a seguir un poco más. Esta lista va a ser muy útil a lo largo de todo el curso. Después la vamos a terminar memorizando. 2 a la 6, 64. 2 a la 7, 128.

2 a la 9, 256. Perdón, me faltó a la 8. 2 a la 8. 2 a la 9, 512. 2 a la 10, 1024. Hasta aquí me acuerdo yo siempre de memoria. Después el resto me puedo acordar a veces y a veces no. Esto es fácil de acordarse porque esto es K. Un K, 2 a la 10, 1024. ¿Sí? Entonces la potencia de 2 más cercana al 1000.

1000 es K. ¿Sí? Te fijo K. Kilo. 2 a la 11. Que es 2048. 2 a la 12. Que es 4096. 2 a la 13. Que es 8192. Y está. Y ahora sí les voy a ser honestos.

De acá en adelante voy a mirar la hoja porque ya son números un poco más difíciles, más largos. 2 a la 14. No voy a mirar la hoja, es 16.000. Sí, voy a mirar la hoja. 384. Y 2 a la 15, y voy a parar aquí, es 32.768. Como vieron, estos números grandes no me los acuerdo. Sí es útil tener presente las potencias de 2, las más fáciles, porque eso me va a permitir transformar rápidamente números.

Por ejemplo, si me piden transformar el 1536, porque surge la resolución de un problema de base 10 a base 2, yo puedo identificar que 1536 es 1024 más 512. Entonces esto es lo mismo que 1024

## 00:25:08 – 00:30:10

más 512 y esto que está aquí es 2 a la 10 más 2 a la 9. Entonces puedo hacer muy fácilmente la transformación porque es 2 a la 10, pongo un 1, 2 a la 9, pongo un 1 y después 2 a la 8, 2 a la 7, 2 a la 6, 2 a la 5, 2 a la 4, 2 a la 3, 2 a la 2, 2 a la 1, 2 a la 0. Pongo un 0. Lo que hice fue, de manera mental, el método del polinomio característico. Descompuse el número en una suma de potencias de 2, con los valores de los dígitos correspondientes, multiplicando a la base, que es 2, con el exponente 10 y con el exponente 9. Y el resto lo completé con todos 0. Ese mismo método es el que utilizo aquí.

16, lo puedo identificar acá, es 2 a la 4. Entonces, para transformar 16, como me pide el ejercicio, en base 10, simplemente digo... Utilizando este mismo método, 2 a la 4, lo voy a hacer explícito para recordarlo, 2 a la 4, todo esto va en base 10, es 2 a la 4 por 2 a la 3 por 2 a la 2 por 2 a la 1 por 2 a la 0 en base 2. Aquí tengo convertida la parte entera. Vamos a la parte fraccionaria. De nuevo, todo esto lo dije porque es el práctico cero.

Después, ya va a estar o bien en nuestra cabeza o bien en algún lugarcito bien identificado con una tabla y hasta que no se aprendan las potencias más simples, la pueden consultar y tratar de descomponer un número de forma rápida con este método. Ahora vamos a la a la expresión de la parte fraccionaria. La parte fraccionaria es 0.16 y aquí si no lo puedo descomponer como un medio o un cuarto no parece muy fácil. Entonces no tengo más remedio que aplicar el método de las multiplicaciones sucesivas. Entonces 0.16 por 2 0.32 0.32 quiero tapar la cámara por 2 0.64 0.64 por 2 es igual 1.28 recuerden que aquí ya voy obteniendo los dígitos de la parte decimal que son estos que están aquí Ahí salí de la cámara, pero me queda más cómodo para escribir, así que lo voy a hacer.

Que después me digan que está mal. 0.28 por 2 es 0.56. Tengo otro dígito. 0.56 por 2 es 1.12. Tengo otro dígito. 0.12 por 2 0.24 0.24 por 2 0.48 Voy a hacer alguno más 0.48 por 2 0.96 0.96 por 2 es igual a 1.92. Y así voy obteniendo los dígitos de la parte fraccionaria. ¿Cuándo me detengo?

Cuando se termine el pizarrón, no. En este caso me detuve ahí porque ya hice 9, podría hacer uno más para que sea un número redondito 10 pero en este caso vemos algo que es bastante común que es que un número que es expresable con un número fijo de dígitos decimales en una base puede no necesariamente ser expresable con un número fijo de dígitos en la otra base de hecho este este número tenemos ahí

## 00:30:11 – 00:35:14

Lo podemos expresar así y sabemos que la expresión aquí no termina, sino que hay un resto ahí que falta completar. Entonces, ¿cuándo detener el método? Lo que yo les hablaba hoy. Bueno, 1 si se obtiene 0. se obtiene cero como parte fraccionaria. Esto es trivial. Fue el ejemplo que vimos en el número 11.25. El número es expresable con dos, tres, cuatro dígitos y a partir de ahí es todo cero.

Entonces me detengo en esos dos, tres, cuatro dígitos hasta obtener el cero. Pero como vemos aquí hay muchos casos en los cuales esto no es posible. Otro caso es detenerse cuando se identifica periodicidad. Esto lo vamos a ver en la parte C del ejercicio donde el número que hay que convertir tiene una expresión periódica y lo vamos a dejar expresado de esa manera. Otra opción, bueno aquí obviamente hay que identificar cuál es el periodo y dejarlo expresado de esa manera. Otra opción es lo que diga la letra. Esto es muy importante, siempre hay que leer la letra. Quizá la letra me decía convierta el número 1616 a base 2 con hasta 5 dígitos decimales. Entonces mi respuesta se tiene que detener aquí y todo lo demás que yo haga Podrá estar bien, podrá estar mal, pero no forma parte de lo que se solicitó como el ejercicio.

Así que esto es muy importante. Hay que leer la letra porque puede indicar un número máximo de dígitos decimales. Y por último, cuatro, cuando se alcanza el límite del sistema de representación. Esto no aplica en este práctico porque no estamos trabajando con un sistema de representación de punto flotante como el que utilizan los computadores, sino que es un práctico matemático de sistema de numeración. Pero cuando se baje a tierra esto a un computador, vamos a ver que se utiliza un cierto formato para expresar los números reales, que son un conjunto denso con una determinada cantidad de dígitos, que son los dígitos que se colocan en la mantiza.

Lo menciono aquí porque ustedes ya lo conocen o lo deberían conocer del curso de métodos numéricos. Que hay una representación que define un número máximo de dígitos y luego hay un error de representación asociado con el epsilon de la máquina, etc. Entonces esto para el práctico, a partir del práctico 2 lo van a poder utilizar. Número de dígitos en la mantiza del sistema de representación de punto flotante. Esto es tema 2 del curso. Así que si no lo entienden ahora, no hay problema, simplemente lo estoy mencionando.

Y bueno, podría haber otra opción que es que no se obtenga cero, ni un número periódico, ni la letra diga nada. Entonces, bueno, 5, un número razonable, lo pongo entre comillas, de cifras. que permita a nosotros docentes evaluar que ustedes entendieron cómo funciona el método. O sea, no hagan dos cifras nada más, tampoco hagan 50 cifras, porque eso no sería un número razonable. Como pueden ver aquí, yo decidí detener la conversión cuando encontré nueve cifras

## 00:35:14 – 00:40:12

decimales. Número razonable. ¿Podría ser 10? Sí, podría ser 10. Decidí hacer 9, también podría haber hecho 8. Y bueno, esto de nuevo, esto lo hice ahora porque es el primer ejercicio en donde surge esto. En el resto de los ejercicios lo voy a simplemente mencionar y no lo voy a escribir. Entonces tenemos que la parte fraccionaria de este número es 001010001. Lo junto con la parte entera y tengo que 16.16 en base 2 es 1000.

0, 0 que es la parte entera, 0, 0, 1, 0, 1, 0, 0, 0, 1 en base 2. Voy a borrar aquí que era del número anterior a convertir para hacer la segunda parte que es pasar el número a base 16. B2. 16.16 en base 10 a base 16. Parte entera, no voy a hacer todo el desarrollo, 16 es la base. La expresión de la base en cualquier sistema de numeración es 10. El número 1 seguido del 0 son los dígitos correspondientes.

Es 1 por la base elevado a la 1 más 0 por la base elevado a 0. Así que parte entera 16 en sistema de base 10 es igual... 1 por 16 a la 1 más 0 por 16 a la 0. Entonces es 1, 0 en base 16. Esto que está aquí vale para cualquier base. La expresión de la base en cualquier sistema es 1, 0.

Entonces ya tengo la parte entera. Es 1, 0. Ahora tengo que hacer la parte decimal. La parte decimal, por más que es 16, 0.16 no es una potencia inversa de 16, entonces no tengo más remedio que hacer el método de las divisiones sucesivas. Entonces 0.16, acá tengo que multiplicar por la base, por 16. Bueno, la tabla del 16 no la aprendí en la escuela. Voy a utilizar los cálculos que ya están hechos aquí. Esto da 2.56. Será fácil de hacer porque son potencias de 2. Pero ahora si viene 0.56, lo multiplico por 16 y me da 8.96.

0.96, lo multiplico por 16 y me da 15.36. el mismo método que estábamos aplicando cuando era base 2, nada más que ahora multiplicando por la nueva base que es 16. Y aquí voy identificando los dígitos. Los dígitos son 2, 8, todas estas cuentas obviamente las dice en el sistema de base 10, que es el que manejamos nosotros. Acá tengo este número 15, que es el dígito. Voy a buscar el azul.

Esto que está aquí, recuerden en el sistema de base 16, los números mayores a 9 se representan con dígitos. Esto es el dígito F. Bueno, y sigo la expresión. 0.36 por 16. Eso da 5.76. 0.76. por 16 da 12.16 0.16 por 16 y bueno cuando la clase es en vivo me quedo aquí a ver si algún estudiante se da cuenta de que esta cuenta ya la hice aquí Entonces lo que ha pasado aquí es que este número va a tener un periodo que se va a repetir.

Es decir, si yo hago esta cuenta, esto me va a volver a dar 2.56 y los dígitos que voy a obtener se van a ir repitiendo. O sea, va a ser 2, 8, F, 5.

## 00:40:14 – 00:45:17

Este número que está aquí también es un dígito. A es 10, B es 11, C es 12. Entonces lo que va a suceder es que la parte fraccionaria de este número 0.16 en base 10 es 0.28F5C Y luego vendría de nuevo 28F5C, 28F5C. Eso es porque este número es periódico. Que se representa, si se acuerdan, con una rayita por encima del periodo. Entonces aquí me detengo. Recuerden, este que está aquí no es necesario hacerlo porque al identificar el 016, esto que está aquí no sería necesario hacerlo. Si lo hacen, no está mal.

Pero sí tienen que identificar correctamente el periodo. El periodo es el conjunto de cifras que se repiten en el mismo orden en la expresión de la parte fraccionaria del número. Entonces aquí me detengo por el criterio de encontrar periodicidad, como les mencioné hoy. Y ya tengo la parte entera y la parte fraccionaria, solamente las tengo que combinar para encontrar que 16.16 en base 10 es el número... 10.28F5C periódico en base 16. Y esa es la respuesta a la parte B del ejercicio. Parte B2 del ejercicio. ¿Sí?

Bueno, como vean, aquí ya lo hice bastante más rápido. Obviamente, como la cuenta era complicada, tuve que usar la hojita. Pero identificamos... un nuevo método, una nueva condición, perdón, para detener el método de las multiplicaciones sucesivas por detección de periodicidad. Los siguientes ejercicios repiten esta metodología. La parte C del ejercicio pide convertir el número 0.0001 así que voy a borrar. Esta parte de aquí, para poder trabajar. Voy a barrar estas potencias de 2, que son muy importantes para todo el curso, pero que ya vamos a tratar de ir incorporando en la cabeza.

Voy a borrar esto de cómo detener el método. Ya hablamos bastante sobre eso. Y voy a utilizar esta parte del pizarrón para hacer la parte C del ejercicio. El número es... cero punto cero cero cero y no me ha faltado ningún cero uno en base 10 primero a base 2 esta es la parte c c1 a base 2 Bueno, ese número no es una potencia inversa de 2, no tengo manera fácil de aplicar lo del polinomio característico en la descomposición, así que me arremango y me pongo a hacer las cuentas. 0.0001 por 2, la tabla del 2 si me la acuerdo, 0.0002.

0.0002 por 2, 0.0004. 0.0004 por 2, 0.0008. 0.0008 por 2, 16. 16. Treinta y dos Sesenta y cuatro 128. 0.001. 128. Todos estos ceros forman parte de la expresión de la parte fraccionaria de este número.

La parte entera yo no lo dije, pero es cero, así que es representable directamente. Ya es un número fraccionario en sí. 0.128.

## 00:45:17 – 00:50:19

Disculpen. 128. Por 2, 0.0256. Ya nos sirve para ir repasando las potencias de 2. 0.0256 por 2, 0.0512. 0.0512 por 2, 0.0512. 1024 0.1024 por 2, 0.2048 0.2048 por 2, 0.4096 0.4096 por 2, 0.8192 0.8192 por 2 y acá aparece el primer 1, porque eso da 1.6384.

Así que después de todos estos ceros aparece el primer 1 en la expresión decimal de ese número. Voy a seguir uno más. 0.6384 por 2. Eso da 1.2768. Y ahora vendría un 0.2768, que tengo que multiplicar por 2, y eso me va a volver a dar un 0. Y como pueden ver, no se detecta una periodicidad en un número razonable de dígitos después del punto de la base. Hice 3, 6, 9, 12, 15, y si quieren hago uno más. El 16 por 2, esto da 0.28. Ni siquiera lo tengo acá en la hoja, así que lo voy a tener que hacer.

8 por 2, 16. Me llevo una. 6 por 2, 12. Y una que me llevaba 13. Y 27 por 2, 54. Para quedar en un número redondito de 16 dígitos. Entonces los dígitos correspondientes son estos que se identificaron aquí. Entonces la expresión de ese número... Lo voy a escribir aquí abajo, aunque me salga un poco de la cámara. 0.0001 en base 10. Es el número. Hay 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13 ceros después del punto.

1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13. Luego hay dos unos. Luego un 0 y la cuenta no terminó, así que esto sigue. En base 2. Y bueno. Como estos números son medio demoníacos, ahora lo tengo que hacer la parte C2. 0.0001 en base 10 a base 16. Tampoco identificable de alguna manera simple para el método de polinomio, así que a remangarse y a calcular.

0.0001 por 16, esta es fácil, da 0.0016. 0.0016 por 16 es 0.256 2 a la 4 por 2 a la 4, 2 a la 8 que es 256, esa es la parte fraccionaria 0.0256 por 16 esto da lo mismo que el 2 a la 12 que ya teníamos anteriormente que era el 4.096. Y ahora 0 punto. 4.096 por 16...

Esto también es una potencia de 2, pero no me da acuerdo, así que me voy a fijar

## 00:50:20 – 00:55:24

aquí. Es 65.536. 6.5536. Ahí aparece el primer dígito diferente de 0 en la expresión decimal de este número en base 16. Bueno, continúo con la conversión. 0.5536. Lo multiplico por 16 y esto da... 8.8576. Tampoco se detecta ninguna periodicidad. Y bueno, aquí vimos que no era periódico. Lo vamos a detener por aquí.

Hicimos cinco números en la representación de base 16 para confirmar que 0.001... Perdón, falta un cero. 0.00... 1 en base 10 es 0.00068 en base 16. Puedo seguir algunas cifras más si quiero, lo que pasa es que ya me aburrí de hacer multiplicaciones. Pero no, bueno, esto es un número razonable de dígitos, no tantos como allá, que permite verificar que se aplicó correctamente el método de, bueno, Nosotros vamos a poder evaluar que ustedes saben calcularlo correctamente.

Y bueno, para terminar el práctico, el último ejercicio que vamos a hacer es convertir la parte D, convertir el número menos 10.25. Menos 10.25 en base 10 a base 2. Esto es D1. Disculpen. D1. Porque D2 va a ser la base 16. Bueno, por suerte acá el número es pequeñito y además fácil de convertir. ¿Por qué? Bueno, porque parte entera... 10 en base 2...

10 en base 10. Puedo hacer las divisiones, pero también puedo expresarlo como parte del polinomio característico. Esto es 2 a la 3, que es 8, más 2 a la 1, que es 2. Entonces... La expresión en el sistema de base 2 es 2 a la 3, 2 a la 2, 2 a la 1, 2 a la 0. Ya lo teníamos en una cuenta anterior. Entonces esta es la parte entera. 1, 0, 1, 0 en base 2. Ahora tengo la parte fraccionaria.

0.25 en base 10, ya habíamos hecho la cuenta en la parte B del ejercicio, es un cuarto, así que es 0.01 en base 2. Si quieren lo hago explícito, como lo habíamos puesto hoy, esto es 2 a la menos 2, entonces me queda 0.01 en base 2. Nada, 0 por 2 a la menos 1 y 1 por 2 a la menos 2. Entonces la expresión del número es 1010.01 en base 2. Pero claro, este número debiera negativo. Y como aquí no estamos trabajando con sistemas de representación como se representan en los computadores, Simplemente la única manera que tengo de expresar un número negativo en un sistema matemático es agregándole el signo de menos delante.

En el tema 1 del curso representación interna de datos vamos a ver cómo se representa este signo de menos de diferentes maneras con sistemas con diferentes propiedades en un computador real. Pero a los efectos de este ejercicio que habla de sistemas de numeración matemático la manera de expresar que este es un número negativo es simplemente identificándolo haciendo explícito el signo. Entonces tengo la resolución del ejercicio ahí. Y ahora la parte de punto 2. Tengo que convertir menos 10.25 en base 10

## 00:55:24 – 00:57:19

a base 16. Esto es bastante fácil. El 10 en base 10 es un dígito en el sistema de representación de base 16, es el dígito A. Así que parte entera 10 en 10 es A en 16. 10 en el sistema de representación de base 10 es el dígito A en el sistema de representación de base 16. Y parte fraccionaria 0.25 en el sistema de representación de base 10 es igual, ya lo habíamos calculado en la parte B de este mismo ejercicio, es 0.4 en el sistema de representación de base 16.

Bueno, entonces tenemos que menos 10.25 en base 10 es menos a.4 en base 16. Y esa es la respuesta del ejercicio. Muy bien, terminamos aquí con la parte expositiva de este práctico, que como ven, este ejercicio y así como los restantes ejercicios en el práctico, Son más que nada para que puedan familiarizarse con el tipo de procedimientos y algoritmos que se utilizan para cambiar de base entre un sistema de numeración y otro y manejar eficientemente o más o menos rápidamente las bases de los sistemas que vamos a utilizar a lo largo del curso, que son la base 2 y la base 16.
