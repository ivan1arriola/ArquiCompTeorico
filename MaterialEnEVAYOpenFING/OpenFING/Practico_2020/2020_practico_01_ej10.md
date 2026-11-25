---
id: "T02_2020_practico_01_ej10"
curso: "Arquitectura de Computadoras"
categoria: "por_tema"
tema_codigo: "T02"
tema: "Representación de datos y codificación"
tipo: "practico_2020"
anio: 2020
numero: 3
titulo: "Práctico 1, ejercicio 10 — Punto flotante"
anuncio_docente_2020: "Práctico 2, ejercicio 1"
duracion: "00:41:37"
fragmentos: 9
subtitulos: 605
palabras: 4379
fuente_vtt: "OpenFING/Practico_2020/vtt_originales/2020_practico_01_ej10.vtt"
archivo_jsonl: "OpenFING/Practico_2020/2020_practico_01_ej10_fragmentos.jsonl"
---

# Práctico 1, ejercicio 10 — Punto flotante (OpenFING 2020)

- **Tema:** T02 — Representación de datos y codificación
- **Tipo:** Clase práctica (2020) | **Año:** 2020 | **Duración:** `00:41:37` | **Fragmentos:** 9 | **Palabras:** 4379
- **VTT original:** `OpenFING/Practico_2020/vtt_originales/2020_practico_01_ej10.vtt` | **JSONL RAG:** `OpenFING/Practico_2020/2020_practico_01_ej10_fragmentos.jsonl`

> **Ejercicio:** numeración de la letra 2023 (Práctico 1, ejercicio 10). En el video el docente lo anuncia como "Práctico 2, ejercicio 1" (numeración del curso 2020). Ver [`README_ejercicios.md`](README_ejercicios.md).


> **Nota para agentes de IA:** Transcripción automática depurada en párrafos sin invención ni corrección académica del texto hablado. Contrastar términos técnicos contra `02_Apuntes_Teoricos/` y citar `id` + marca temporal.

## Índice de bloques (5 min)

| Bloque | Rango | Palabras | Inicio texto |
|---:|---|---:|---|
| `p001` | `00:00:00 – 00:05:02` | 619 | Bien, este es el video correspondiente al práctico 2 del curso de arquitect... |
| `p002` | `00:05:02 – 00:10:05` | 468 | 1, 1 en base 2 por 2 a la menos 7 y voy a mover el exponente como les dije ... |
| `p003` | `00:10:05 – 00:15:05` | 522 | que tengo aquí a 5 bits. Me queda 0, 1, 1, 1, 0. ¿Sí? Este es el signo. Est... |
| `p004` | `00:15:09 – 00:20:13` | 456 | exponente y mantiza. Y con eso completo la primera parte de la representaci... |
| `p005` | `00:20:14 – 00:25:20` | 515 | de el número 1 más el número 2 queda igual a la representación de punto flo... |
| `p006` | `00:25:20 – 00:30:23` | 511 | Tengo que, como habíamos visto anteriormente, restar los exponentes. Menos ... |
| `p007` | `00:30:23 – 00:35:22` | 641 | no estén muy prácticos, es sumar el resultado con el número que se restó y ... |
| `p008` | `00:35:25 – 00:40:29` | 561 | dígitos, así que tengo que continuar. Pongo un 0. 1, 1, 1, 0, 1, 0, 0 es ma... |
| `p009` | `00:40:30 – 00:41:37` | 86 | el exponente es 1, 0, 0, 0, 0, 1 y la mantiza es la que empieza aquí. Dos u... |

---
## 00:00:00 – 00:05:02

Bien, este es el video correspondiente al práctico 2 del curso de arquitectura de computadoras, correspondiente a ejercicios de representación de punto flotante. El ejercicio que vamos a resolver en el pizarrón es el ejercicio 1 del práctico 2. El enunciado está en el pizarrón y lo tienen también en los apuntes. Se pide representar 67 por 2 a la menos 7 y 37 por 2 a la 7 en una representación de punto flotante de 16 bits, en donde hay un bit para el signo, 5 bits para el exponente y 10 bits para la mantiza. Y luego hay que operar con los números sumándolos y dividiendo el primero entre el segundo. Vamos a empezar con la primera parte. La primera parte pide representar los dos números en una representación concreta. En estos ejercicios, bueno, siempre es muy importante leer la letra, pero en estos casos es muy relevante porque el contenido de la letra nos brinda la posibilidad de saber con cuántos bits vamos a contar para la representación y eso será relevante para la presentación del resultado.

En este caso nos indican que la representación de puntos flotantes es de 16 bits, que hay 5 bits reservados para el exponente y 10 bits reservados para la mantiza. Y eso lo vamos a tener en cuenta para la expresión de los números que vamos a transformar. La representación de estos números en puntos flotantes es este. Algo simple, bueno primero porque son números pequeños y segundo porque ya están expresados como potencias de 2. Entonces vamos a utilizar esa representación del número en la letra para construir la representación de cada uno de esos números en el sistema de puntos flotantes indicado. Entonces vamos a representar 67 por 2 a la menos 7.

Recuerden que la representación de un número en un sistema de punto flotante tiene esta forma menos 1 elevado al signo por la base 2 elevado al exponente por un número de la forma punto 1 punto m en donde el 1 es por la expresión normalizada por aquí para que quede diferente de el punto decimal la representación del número está en representación normalizada en donde m es la mantis el número expresado en forma de 1 punto y elementiza.

Entonces, bueno, vamos a proceder a representar el número 67 por 2 a la menos 7. Lo primero que voy a hacer es tomar el número 67, que está en base 10, y pasarlo a base 2. Este número se puede transformar de forma simple porque está muy cerca de una potencia de 2, que es 64. Entonces vamos a aplicar de manera rápida, el método del polinomio característico que vimos en el práctico 0. Vamos a descomponer el 67 en sumas de potencias de 2. Entonces esto va a ser 64, el 32 no lo incluyo, el 16 no lo incluyo, el 8 no lo incluyo, el 4 tampoco lo incluyo, porque me pasaría, si incluyo el 2 y si incluyo el 1.

Yo voy a anotar aquí, recuerden, esto es 64... Esto es 2 y esto es 1. Cuando se suma esto con el polinomio característico da 67. Lo hago así porque es el primero y los otros ya los voy a hacer automáticamente. Entonces ahí ya tengo la representación del número 67 en un sistema de representación binario. Que es parte de lo que necesito para realizar la... la representación de la mantiza. Para expresarlo en la forma normalizada necesito realizar una transformación que consiste en mover el exponente tantos lugares como sea necesario para que el punto decimal me quede aquí. Entonces 67 en base 10 por 2 a la menos 7 es igual 1, 0, 0, 0, 0,

## 00:05:02 – 00:10:05

1, 1 en base 2 por 2 a la menos 7 y voy a mover el exponente como les dije hoy 1, 2, 3, 4, 5, 6 lugares por lo cual el punto decimal va a quedar aquí Y lo que hice fue dividir el número. Por lo tanto, para que se mantenga la... La representación voy a tener que multiplicar esto por 2 a la 6, que son los 6 lugares que corrí la cifra decimal para la derecha.

Entonces aquí ya tengo la expresión normalizada del número para poder incluir en la representación de punto flotante. No lo mencioné, pero este número es positivo, así que el signo va a ser 0. Así cuando elevé menos 1 a la 0 me queda 1. Y por último tengo que representar el exponente. Recuerden que el exponente se representa en desplazamiento. Y el valor utilizado para el desplazamiento es D igual 2 a la n-1 menos 1. Siendo n el número de dígitos para el exponente en la representación.

En este caso tengo 5 bits para el exponente así que n igual 5. N igual 5, entonces D es 2 a la 5 menos 1, menos 1. 2 a la 4 que es 16, menos 1, 15. ¿Sí? Y entonces, como en toda representación de desplazamiento, lo que tengo que expresar es un valor e representación del exponente como el valor real más el desplazamiento. Este va a ser el valor que va a estar en la representación. Bueno, entonces... cuando había hecho esta cuenta puedo juntar estos valores aquí y esto me queda igual a 2 a la menos 7 por 2 a la 6 producto de potencia igual base se suman los exponentes me queda 2 a la menos 1 y ese es el valor del exponente originalmente el valor era menos 7 Pero como tuve que desplazar 6 lugares para que quedara 1 punto de la mantiza en forma normalizada, me quedó al final menos 1 como exponente.

Entonces lo que tengo aquí es que E es menos 1 más 15 igual 14. Obviamente este 14 está en base 10, lo debo expresar en sistema binario para poder incluirlo en la representación. Y bueno, de nuevo hago el método del polinomio característico, 14 es 8... 14 es 8... y 4, 12, y 2, 14, y en las unidades 0, en base 2. Y ahí ya tengo expresado el signo, que como les dije es 0, el coeficiente que multiplica a la base y el exponente.

Lo que sí tengo que tener en cuenta es lo que hablé al principio. La representación tiene 16 bits, por lo cual la representación de este número tendrá 1 bit para el signo, que será 0. Luego 5 bits para el exponente, quiere decir que tengo que completar este número

## 00:10:05 – 00:15:05

que tengo aquí a 5 bits. Me queda 0, 1, 1, 1, 0. ¿Sí? Este es el signo. Este es el exponente. Y luego viene la mantiza. Que es esta que está aquí. 0, 0, 0, 0, 1, 1. 4 ceros.

1, 1. Y también la tengo que completar a los 10 bits correspondientes. Acá tengo 6 así que incluyo 4. Y esta es la representación del número 67 por 2 a la menos 7. Mantiza. Bueno, la hice un poco detallada por ser la primera. Ahora el segundo lo voy a hacer más rápido. Tengo que aplicar exactamente el mismo procedimiento. Tengo 37... Por 2 a la 7, bueno, tomo el 37 en base 10, que es 32, el 16 no lo sumo, el 8 no lo sumo, porque me estaría pasando, el 4 sí lo sumo, el 2 no lo sumo y el 1 sí lo sumo.

32... más 4, más 1. El método de polinomio característico que vimos en el práctico 0. Y esta es la expresión binaria del 37. Obviamente que podría ser el método de las divisiones sucesivas, y en caso de números grandes lo tengo que hacer, pero en este caso, que son números pequeños y están cercanos a la potencia de 2, puedo hacer bastante eficientemente, mentalmente, la representación aplicando el método del polinomio característico. Bueno, ahora vamos a pasar a realizar la normalización necesaria para que el número quede en su expresión en el sistema de representación de punto flotante.

Básicamente es el mismo procedimiento que vimos anteriormente. Tengo que modificar la 37 por 2 a la 7. es este valor que tengo aquí 1, 0, 0, 1, 0, 1 por 2 a la 7 y tengo que correr 1, 2, 3, 4, 5 lugares para que me quede la expresión normalizada por lo cual aquí tengo que multiplicar por 2 a la 5 el mismo procedimiento que hice aquí ya puedo sacar de aquí el exponente producto de potencias de igual base, esto resulta ser 2 a la 12.

Entonces tengo la expresión del 37, el exponente es 12, por lo cual tengo que aplicar lo mismo que está aquí, la representación del exponente en representación de desplazamiento va a ser e más d igual 12 más 15, Que es 27. ¿Sí? Bueno, 27 en base 10. De nuevo puedo hacer rápidamente la conversión porque es 16 más 8, 24. El 4 no lo sumo, el 2 sí lo sumo y el 1 sí lo sumo. 16 más 8, 24, más 2, 26, más 1, 27.

Esa es la representación del exponente en un sistema de desplazamiento con este sistema de puntos flotantes. Este número también es positivo, así que su signo también es 0, por lo cual ya puedo proceder a la representación del número, que es 0. En este caso el exponente ya tiene los 5 dígitos, así que no tengo que completar nada. Simplemente lo pongo... Y luego tengo la mantiza que es 0, 0, 1, 0, 1 y tengo que completar con los 10 lugares indicados para la mantiza. Y del mismo modo que hicimos allá arriba tengo signo,

## 00:15:09 – 00:20:13

exponente y mantiza. Y con eso completo la primera parte de la representación en el sistema que me indicaron. Recuerden que siempre es importante leer la letra para saber cuántos dígitos tengo que utilizar para la representación. La segunda parte del ejercicio solicita sumar ambos números. Entonces vamos a proceder a sumar ambos números. Para poder operar con los números, lo que tengo que hacer es el procedimiento aritmético habitual.

Tengo que llevar ambos números a una base común. Perdón, a un exponente común. A una base común ya están. Llevar ambos números a un exponente común. Una vez que estén ambos números expresados en el mismo exponente simplemente debo operar con la parte correspondiente a la matiza tomando en cuenta la normalización. Para llevar un número al exponente del otro tengo dos opciones o llevo el más pequeño al exponente del más grande o el más grande al exponente del más pequeño.

La opción más conveniente es llevar al exponente mayor porque el número ya me quedará normalizado va a ser de la forma 1 punto bueno entonces tengo que llevar este número que es el que tiene exponente menor a este número segundo que es el que tiene el exponente mayor Para eso tengo que analizar los exponentes. El exponente de este número es menos 1 cuando ya lo tengo en su expresión normalizada y el exponente de este número es 12 cuando ya lo tengo también en su expresión normalizada. Entonces implica realizar un shift, un corrimiento, multiplicar por la base que es lo mismo, de tantas posiciones como la diferencia entre el exponente del número 1 y el exponente del número 2.

La diferencia, la distancia que hay entre los dos exponentes. La distancia esta entre E1 y E2 es la distancia entre menos 1 y 12 y esto es 13. Esto significa que tengo que tomar el número de exponente menor y hacer un corrimiento de su mantiza, con este shift, 13 lugares. Shift de la mantiza. del primer número 13 lugares a la derecha. Y aquí ya vemos que tenemos un problema porque la representación de punto flotante que estamos utilizando no me permite realizar este shift de 13 lugares dado que solamente 10 bits están destinados para la representación de la mantiza.

Entonces lo que va a pasar es que cuando se empiece a hacer el shift Voy a ir perdiendo los dígitos, en este caso del primer número, aquí arriba, los dígitos que tienen un determinado valor. Cuando empiece a hacer el shift, esto va a quedar todo cero. Entonces voy a terminar sumando el segundo número con otro número cuya mantiza va a ser cero. Lo que va a suceder es que la representación de punto flotante

## 00:20:14 – 00:25:20

de el número 1 más el número 2 queda igual a la representación de punto flotante del número 2. Y esto es un fenómeno que se conoce, un fenómeno numérico, cuando se utiliza este tipo de representaciones, que se conoce como shift out. El shift out lo que plantea es justamente eso, la representación de punto flotante de x más y es igual a la representación de punto flotante de X siempre que X sea mucho menor que Y. O sea, en ciertos casos. Formalizando, bueno, esto no forma parte del curso, pero lo deben saber del curso de métodos numéricos, lo que sucede es que yo puedo expresar la representación de punto flotante de esta suma como X por 1 más Y sobre X.

¿Sí? Y esto es igual a la representación de punto flotante de X si este número que está aquí, Y sobre X, es menor o igual que un cierto valor que depende del sistema de representación de punto flotante, que es lo que se conoce como el epsilon de la máquina. Para formalizar un poco más y no quedarnos con esta desigualdad que no es muy estricta, no es muy precisa. Entonces lo que está pasando es que estoy sumando un número muy grande con un número muy pequeño que me implicaría realizar una operación que queda por fuera de la precisión del sistema de representación de punto flotante que estoy utilizando.

Así que el resultado de la suma es exactamente el resultado del número más grande, en este caso el N2. Bueno, la última parte del ejercicio solicita una nueva operación que es dividir el primer número entre el segundo. Aquí lo que vamos a hacer es aplicar de nuevo las reglas de la dinmética para, en este caso, producto o división de potencias de igual base. Entonces, recuerden, voy a tener n1 como menos 1 al signo de 1 por 2 al exponente de 1 por 1 punto de la mantiza de 1 y el n2 como menos 1 a la s2 por 2 a la exponente de 2 por 1 punto m2 Bueno, el producto N1 por N2.

Y cuando digo producto también me refiero a la división. Así que voy a poner producto o división. Voy a arreglar. El producto o la división por... Perdón. Por... O división por N2 es igual. Menos 1... a la S1 sobre S2 por producto de potencias de igual base se suman los exponentes.

División de potencias de igual base se restan los exponentes. Entonces me queda E1 más menos E2. Más si es una multiplicación, menos si es una división. Por Y luego tengo que operar con estos números, este 1.m1 por o dividido 1.m2. Esto es simplemente una regla aritmética de cómo se opera con números con esa forma. No depende de la representación que estamos utilizando. Y es lo que voy a hacer aquí. Voy a tomar los números que tengo que dividir.

Bueno, ambos números, primero y segundo, eran positivos, por lo cual el signo del producto de la división, signo positivo. Cero. Tengo que exponente...

## 00:25:20 – 00:30:23

Tengo que, como habíamos visto anteriormente, restar los exponentes. Menos 1, menos 12. Eran los exponentes de los números n1 y n2, por lo cual me queda... Recuerden que esto está en base 10, por lo cual tengo que pasarlo a la representación de desplazamiento. E es igual a E más 15... E es igual a menos 13 más 15, igual 2 en base 10.

Bueno y el último paso que nos queda es operar. con las partes que tienen las mantizas. Por lo cual, lo voy a copiar aquí, ustedes lo tienen en la parte anterior del video, yo ahora borré el pizarrón, pero lo tengo aquí. Lo que tengo que realizar es 1.0011 dividido... 1.001010. El 1.m1 era esto y el 1.m2 era esto. Bueno, vamos a hacer esta división, son números binarios, hay que arremangarse y hacer la división en binario.

Lo primero que voy a hacer es multiplicar arriba y abajo por 2 a la 6, o sea mover 6 lugares la coma, y eso me va a llevar a que esto quede 1, 0, 0... 0 0 1 1 sobre 1 0 0 1 0 1 0 y esta es la división que voy a hacer aquí en binario entonces vamos a plantear 1 4 ceros y 2 unos dividido 1, 0, 0, 1, 0, 1, 0. Bueno, y aquí hay que hacer la división. Vamos a hacerlo con el método largo, como nos enseñaron en la escuela, porque es la primera división compleja del sistema binario que vamos a hacer en estos videos.

Y además porque tengo que calcular tantos dígitos binarios como son necesarios por parte del sistema de representación. Voy a tener que calcular 10 dígitos para poder poner en la mantiza. Entonces esta operación la voy a tener que realizar hasta obtener 10 dígitos en el resultado. Bueno aquí cuando divido en el sistema binario algo que es fácil es que los posibles dígitos son o 0 o 1. Si el número que divido es más grande que el número del divisor el resultado es 1 y si el número es menor es 0. En este caso yo puedo ver que este número es menor que este otro porque este tiene un 0 aquí y este tiene un 1 aquí.

Así que el resultado de la división entera es 0, 0 puntos. Y para proceder con el primer dígito después del punto, hago como en la escuela, pongo un 0. Y ahora, bueno, este número me quedó de 8 dígitos, por lo cual es divisible por este, queda 1. Y ahora el método largo que habíamos hablado. 1, 0, 0, 1, 0, 1, 0 y resto. 0, menos 0, 0. 1, menos 1, 0. 1, menos 0, 1. 0, menos 1, 1.

Pero le tuve que pedir al de la izquierda, que como no tiene le va a pedir a este, y como no tiene le va a pedir a este, por lo cual me quedan unos hasta acá. ¿Sí? Una manera fácil de verificar la operación, sobre todo al principio cuando

## 00:30:23 – 00:35:22

no estén muy prácticos, es sumar el resultado con el número que se restó y tiene que dar el primero. Entonces 0 más 0, 0. 0 más 1, 1. 1 más 0, 1. 1 más 1, 0 y me llevo 1. 1 más 1 que me llevaba, 0 y me llevo 1. 1 más 1 que me llevaba, 0 y me llevo 1. ¿Sí? 1 que me llevaba más este 1, 0, y me llevo 1, me queda aquí. Así que el resultado es correcto. Para proceder con la siguiente cifra, de nuevo bajo un 0 y divido este número entre este.

Este número es mayor que este, por lo cual me queda un 1. Y vuelvo a realizar la resta del número 1, 0, 1, 0. 0 menos 0, 0. 0 menos 1, 1. Este le pidió al otro, queda 1. Este de acá quedó en 0, queda 1. Este de acá prestó, quedó en 0, queda 0. 1 menos 0, 1. Y 1 menos 1, 0. Hacemos la verificación de nuevo, después no lo vamos a hacer en todos los casos.

0 más 0, 0. 1 más 1, 0 y me llevo 1. 1 y 1 que me llevaba, 0. Me llevo 1. 1 más 1, 0 más 1 que me llevaba, 1 y me llevo 1. 0 más 1 que me llevaba, 1. Y 1 más 0, 1. Y 0 más 1, 1. Así que la operación es correcta. Bueno, ahora bajo otro 0. ¿Sí? Y veo que este número sigue siendo mayor que aquel, así que me queda un 1 más.

Y de nuevo pongo el número 1, 0, 0, 1, 0, 1, 0. Y resto. 0 menos 0, 0. 0 menos 1, 1. Este le prestó al otro, así que queda en 0. 1 menos 1, 0. 1 menos 0, 1. 0 menos 0, 0. 1 menos 1, 0. Este es el resultado. Para la siguiente cifra bajo un 0. Y aquí veo que este número, que es 1, 0, 0, 1, 0, 0, es menor que aquel número que está allá.

Entonces me queda un 0. Aquí no tengo que hacer la resta, simplemente paso al siguiente número decimal. Pongo un 0. 1, 0, 0, 1, 0, 0, 0. Es menor que el divisor, por lo cual va otro 0. Bajo otro 0 para la siguiente cifra. Bueno, ahora sí tengo un número de 8 dígitos acá y allá son solamente 7, así que aquí va un 1. Y ahora tengo que hacer sí la resta porque multipliqué.

1, 0, 0, 1, 0, 1, 0. Y resto. 0 menos 0, 0. 0 menos 1, 1. Este pidió al otro, queda 1. Este pidió al otro, quedaba 1, pero como le resta queda 0. Este queda 0 porque le prestó a los anteriores. 0 menos 0, 0. 0 menos 1, 1. Y este prestó a los anteriores. Bueno, para la siguiente cifra decimal, vuelvo a bajar un 0, veo que este número es más grande, así que queda un 1.

Y vuelvo a hacer la cuenta. 100, 10, 0, menos 0, 0, 0, menos 1, 1, 0. Le tuve que pedir al de al lado, así que aquí me queda 0, 1 menos 1, 0, 0 menos 0, 0, 0 menos 0, 0, 0 menos 1, 1. Nueva cifra decimal, 0. Este número entra allá, así que va otro 1. Y aquí queda 1, 0, 0, 1, 0, 1, 0. 0 menos 0, 0. 0 menos 1, 1. Este le prestó al otro, así que queda 0.

0 menos 1, 1. Este pidió, así que se quedó con 1. Este quedó con 1. Y este prestó para allá, así que quedó en 0. Voy a seguir trabajando porque recuerden que necesito tantos dígitos aquí como sean necesarios para completar la mantiza. Y aquí recién tengo 8

## 00:35:25 – 00:40:29

dígitos, así que tengo que continuar. Pongo un 0. 1, 1, 1, 0, 1, 0, 0 es mayor que aquel número, así que va otro 1. ¿Sí? Y vuelvo a hacer la cuenta. 1, perdón, 0. 1, 0, 0, 1, 0, 1, 0. 0 menos 0, 0. 0 menos 1, 1. Este le presto al otro, así que queda en 0.

0 menos 1, 1. Este le presto al otro, así que queda en 0. 1 menos 0, 1. ¿Sí? Y 1 menos 1, 0 no lo pongo. Una nueva cifra. Bajo el 0 y veo que este número es mayor que este. Así que va nuevamente un 1. Y planteo de nuevo la resta. 1, 0, 0. 1, 0. 1, 0.

0 menos 0, 0. 0 menos 1, 1. Este le prestó al otro así que quedó en 0. 0 menos 1, 1. Este le prestó al otro así que quedó en 0. 0 menos 0, 0. 1 menos 1, 0. 0, 1, 0, 1. Una nueva cifra. 0. Este número de aquí es menor que el divisor así que aquí aparece un 0.

Y aquí ya completé 1, 2, 3, 4, 5, 6, 7, 8, 9, 10 y una más porque voy a necesitar, porque este número lo voy a tener que normalizar. Entonces cuando multiplique por la base, menos 1, este punto va a pasar para aquí y yo me voy a quedar con las 10 cifras correspondientes para la mantiza. ¿Se aclaró? Ese es el criterio de parada. ¿Se acuerdan cuando en el práctico cero vimos que cuando había que hacer una conversión, una operación, era relevante analizar los datos del problema o de la letra para saber cuándo detenerse? Bueno, aquí la detención se realiza cuando tengo todos los dígitos correspondientes para la representación en la mantiza. Entonces, este resultado que está aquí es 0.13.

1, 1, 2 ceros. 1, 1, 1, 1, 1, 0. Terminé la parte operativa, pero veo que este número, como les dije, no está normalizado. Por lo cual, para normalizarlo, tengo que multiplicarlo, o sea, correrlo 1 para la izquierda, por lo cual es multiplicarlo por menos 1. Esto es lo mismo que 1.110011110 por 2 a la menos 1. Hice un shift hacia la izquierda, multiplicar por 2 a la menos tantos lugares que haya movido el número.

Entonces el exponente que acá me había quedado menos 13, en realidad tengo que considerar este resultado de la normalización. Por lo cual si yo tenía como exponente el 2 en base 10, al normalizar... Resulta que E es 2 en base 10 menos el exponente que está acá. Menos 1. Todo esto en base 10. Que es 1 en base 10.

Que es la representación que yo tenía con 5 dígitos en el exponente. 0, 0, 0, 0, 1 en base 2. Espero que se haya entendido bien esto, que es que el exponente surgió de la operación aritmética, pero resulta que luego, al operar con las partes de las mantizas, resultó que el número quedó en una forma no normalizada. Entonces para normalizarlo tengo que hacer un corrimiento, eso implica la multiplicación por la base a un determinado exponente y lo tengo que tener en cuenta en la representación del número. Por lo cual el resultado, para finalizar el ejercicio, es el signo era positivo, por lo cual es 0,

## 00:40:30 – 00:41:37

el exponente es 1, 0, 0, 0, 0, 1 y la mantiza es la que empieza aquí. Dos unos, dos ceros, cinco unos y un cero. ¿Sí? Este signo. Exponente. Y por último la mantiza. Y esa es la representación del resultado de la división del primer número sobre el segundo en el sistema de representación de punto flotante que nos proponía el ejercicio.

Con un bit para el signo, cinco bit para el exponente y diez bit para la mantiza. Con esto terminamos el ejercicio.
