---
id: "T04_2020_practico_05_ej06"
curso: "Arquitectura de Computadoras"
categoria: "por_tema"
tema_codigo: "T04"
tema: "Circuitos secuenciales, flip-flops, contadores y memorias RAM"
tipo: "practico_2020"
anio: 2020
numero: 7
titulo: "Práctico 5, ejercicio 6 — Contador de números primos"
anuncio_docente_2020: "Práctico 5, ejercicio 6"
duracion: "00:24:50"
fragmentos: 5
subtitulos: 321
palabras: 2250
fuente_vtt: "OpenFING/Practico_2020/vtt_originales/2020_practico_05_ej06.vtt"
archivo_jsonl: "OpenFING/Practico_2020/2020_practico_05_ej06_fragmentos.jsonl"
---

# Práctico 5, ejercicio 6 — Contador de números primos (OpenFING 2020)

- **Tema:** T04 — Circuitos secuenciales, flip-flops, contadores y memorias RAM
- **Tipo:** Clase práctica (2020) | **Año:** 2020 | **Duración:** `00:24:50` | **Fragmentos:** 5 | **Palabras:** 2250
- **VTT original:** `OpenFING/Practico_2020/vtt_originales/2020_practico_05_ej06.vtt` | **JSONL RAG:** `OpenFING/Practico_2020/2020_practico_05_ej06_fragmentos.jsonl`

> **Ejercicio:** numeración de la letra 2023 (Práctico 5, ejercicio 6). En el video el docente lo anuncia como "Práctico 5, ejercicio 6" (numeración del curso 2020). Ver [`README_ejercicios.md`](README_ejercicios.md).


> **Nota para agentes de IA:** Transcripción automática depurada en párrafos sin invención ni corrección académica del texto hablado. Contrastar términos técnicos contra `02_Apuntes_Teoricos/` y citar `id` + marca temporal.

## Índice de bloques (5 min)

| Bloque | Rango | Palabras | Inicio texto |
|---:|---|---:|---|
| `p001` | `00:00:01 – 00:05:02` | 500 | Práctico 5, ejercicio 6. Bueno, lo que vamos a ver ahora es la resolución d... |
| `p002` | `00:05:02 – 00:10:01` | 456 | Si estoy en el 11 y me vi en el flanco, me voy al 13. Entonces acá lo que v... |
| `p003` | `00:10:03 – 00:15:04` | 440 | que es el 5, Q3 vale 0. Cuando estoy en el 0111, 0111, Q3 vale 1. Cuando es... |
| `p004` | `00:15:06 – 00:20:04` | 413 | y también podemos agrupar este 1 que quedó formando otro grupo de ocho y es... |
| `p005` | `00:20:13 – 00:24:50` | 441 | Uno que es Q2 y otro que es Q1. Y después tenemos el propio Q3 con Q2 negad... |

---
## 00:00:01 – 00:05:02

Práctico 5, ejercicio 6. Bueno, lo que vamos a ver ahora es la resolución de este ejercicio, que lo que nos pide es construir un registro contador que cuenta solamente los números primos que están entre 0 y 15. Nos pide que lo haga en cada pulso del reloj, o sea que tiene que ser un circuito sincrónico. Y después nos dicen los números primos. Tenemos que pasar por el 2, el 3, el 5, el 7, el 11 y el 13. Existen varias maneras de resolver este ejercicio. Voy a mostrar una de ellas. Lo primero que tenemos que hacer es construir la máquina de estados asociada al comportamiento que se pide.

Entonces vamos a ir del estado 1 al 2. Perdón, del 2 al 3. Un estado 5. Vamos a tener un estado 7. Un estado 11. Un estado 13. Y luego volver al 2. Entonces, si nosotros vemos, hay seis estados. Esto lo podríamos modelar con tres flip-flops. Y podríamos hacer la tabla con los tres estados, los estados siguientes y las salidas.

Eso sí, las salidas serían cuatro valores, dado que el conjunto de números va entre el 2 y el 13. Y se puede hacer y eso funciona, pero existe un pequeño truco que es darse cuenta de que la salida coincide, la podemos hacer coincidir con el número del estado. Es decir, generar estados del 0 al 15 y que la salida esperada sea la que coincida con el número del estado. Eso nos agrega un flip-flop más, pero nos elimina mucha circuitería que sería utilizada para la salida.

Entonces, vamos a llenar la tabla con el comportamiento que se espera. Los estados importantes, digamos acá, bueno, el estado 0-0, 0-0-0-1... Bien, el 0, 0, el 0 y el 1 son estados por los que nunca va a pasar este sistema, ¿verdad? El 2 sí, el 5 también. El 7 también. El 11 también. El 12 no. Y el 13 sí. Bien.

Entonces, hay estados por los cuales no va a pasar, que no los escribí para ahorrar un poco de tiempo. Pero lo ideal sería hacer la tabla completa. Con el 1, 1 voy a agregar alguno más. El 6. El 1, 0. Y así. ¿Sí? Pero los estados por los cuales, de nuevo, voy a pasar, son el 2. Del 2 me quiero ir al 3. Del 3 al 5. Del 5 al 7.

Del 7 al 11. Del 11 al 13. Y del 13 volver al 2. Entonces, ¿cuál es el estado siguiente? Si yo estoy en el 2... y me viene un flanco de reloj, mi estado siguiente va a ser el 3. Entonces me voy a ir al 0011. Si estoy en el 3 y me viene el flanco, me voy a ir al 5, 0101. Si estoy en el 5 y me viene el flanco, me voy al 7, 0111. Si estoy en el 7 y me viene el flanco, me voy al 11, que es el 101.

## 00:05:02 – 00:10:01

Si estoy en el 11 y me vi en el flanco, me voy al 13. Entonces acá lo que vamos a poner es el 1110. Perdón, este no es el 13. Este es el número correcto para el 13. Acá lo escribí mal. Esto es el 01, porque después viene el 14, que ese sí es 110, y el 15 que es todo 1. Entonces, del 11 me voy al 13 y del 13 me voy a ir al 2. 0010. Bien, entonces... Yo con eso tengo marcado el funcionamiento de mi máquina de estados.

¿Qué pasa con los otros estados que no van a ser alcanzables? Bueno, si yo estoy en el 0,0 no me importa. ¿Qué pasa si viene el flanco? Lo mismo si estoy en el 1. Lo mismo en el 4. Entonces lo voy a indicar con las X que significa don't care. Que pueden ser un 0 o un 1, me da lo mismo. Y eso me ayuda a que cuando yo construya el diagrama de Carnot. Se simplifique, se maximice la simplificación de la ecuación de salida. La ecuación resultado.

Entonces en todos los estados. que no me interesan o por los cuales no voy a pasar, los marco con una X. Y me quedan el 14 y el 15. Bien. ¿Sí? Bueno, ya que estamos voy a completar esta tabla. El 8. El 9. Y el 10. Y el 12. Bien, entonces ahora lo que tenemos que hacer son los diagramas de Carnot asociados a cada uno de los flip-flops que voy a tener en la salida.

00 01 1, 1 y 1, 0. 0, 0. 0, 1. 1, 1 y 1, 0. Recuerden que solo puede haber un cambio entre valores adyacentes en el Carnot. Y acá vamos a poner Q3, Q2, Q1 y Q0. ¿Sí? Y yo acá me gusta poner una indicación de dónde estoy para completarlo más rápido.

1, 2, 3, 0. 1, 2, 3, 4, 5, 6, 7. Esto nomás me estoy poniendo una indicación de a qué número corresponde. El 1, 0, 0, 0 es el 8, 9... 10 y 11 tenemos el 12 el 13 el 14 y el 15 eso no es importante lo que es importante es que en cada posición se ponga el valor que corresponde entonces en nuestro caso vamos a poner para q estamos evaluando la variable q3 entonces Cuando, voy a ver los casos específicos y después veo el resto.

Cuando Q3, perdón, cuando estoy en el estado 0010, es decir 0010, que es este de acá abajo, que es el 2, Q3 vale 0. Cuando estoy en el estado 0011, Q3 vale 0 también. 0011, Q3 vale 0. Cuando estoy en el estado 0101, 0101,

## 00:10:03 – 00:15:04

que es el 5, Q3 vale 0. Cuando estoy en el 0111, 0111, Q3 vale 1. Cuando estoy en el 1011, 1011, Q3 vale 1. Y cuando estoy en el 1101, que es este, el 13, Q3 vale 0. Bien. Ahora, en el resto de los casos, cuando estoy en el 0000, vale X. Cuando estoy en el 0001, vale X. Y en todos los que no completé, vale X. Entonces, voy a completar con las X.

Bueno, y ahora lo que tengo que pasar es hacer la agrupación. de cada uno entonces recuerden que tengo que agrupar lo más grande posible manteniendo las potencias de 2 y puedo agrupar con las x yo tengo que agrupar los 1 entonces en el caso de acá de este 1 no puedo hacer un grupo con el 1 que está más a la derecha porque me quedaría un grupo de 6 entonces hago esta agrupación de 4 y después El otro 1 y la otra agrupación también con esas 4. Entonces Q3... La ecuación de Q3 va a ser... Va a ser Q2... Por... Q1...

Más... Porque acá hay que ver cuál es el que no cambia, la variable que cambia desaparece y la que no cambia es la que se mantiene. Entonces Q2 se mantiene, aparece en este término. Y luego Q1 se mantiene, aparece en este término. En este caso Q3 aparece porque se mantiene por Q2 negado. Los dos aparecen, pero de los términos que están en Q1 y Q0 no aparece ninguno dado que todos cambian. Entonces esta es la ecuación que corresponde a Q3.

Y ahora vamos a hacer lo mismo con cada uno de los otros. Lo siguiente no lo voy a explicar tanto porque es repetir el mismo proceso. Bueno, entonces ahora que ya escribí las ecuaciones de... Escribí los diagramas de Carnot en los otros tres próximos estados. Veamos esto. Así lo hicimos. el diagrama de Carnot al próximo estado de Q3 y ahora decimos lo mismo de Q2, de Q1 y de Q0 y lo que voy a hacer es empezar a agrupar para agrupar en Q2 recuerden que en el diagrama de Carnot podemos agrupar los adyacentes así que estos dos nos quedarían juntos después nos queda un 1 sin agrupar que lo podemos agrupar con estos cuartos entonces la ecuación del estado siguiente del cubo siguiente sería estoy ahora en este primer término sufre negado porque no cambia y término negado que no cambia el otro término que es 2 negado por un 0 ahora vamos a agrupar un 1 hay dos 1 acá que los podemos agrupar y a 8

## 00:15:06 – 00:20:04

y también podemos agrupar este 1 que quedó formando otro grupo de ocho y este uno que está acá también lo podemos agrupar con otro grupo de ocho en realidad este grupo de ocho que está acá Ese no es necesario. Lo voy a eliminar. Voy a volver a marcar los que quedan. Queda este, porque en realidad este agarra a los tres unos y este otro que agarra al uno que faltaba. Entonces, en definitiva, la ecuación de q1 es q2 q2 solo porque acá es el que no cambia y acá cambian todos más el otro término que es el de este grupo de acá que va a ser Q0 negado.

Y en este Q2 no es negado, perdón, porque está en 1, el valor. ¿Sí? Vieron que cuanto más grande es el grupo que yo formo, menos términos aparecen en la ecuación. Y después vamos a agrupar Q0. Acá tenemos... hay varios unos que están todos juntos hay uno que está un poquito más lejos del otro lado entonces podemos agrupar a este que está lejos con estos cuatro y estos dos los voy a agrupar en el grupo en lo más grande que pueda que sería de esa manera entonces Uno de los términos sería Q3 negado por nada porque los otros se van.

Y el otro término sería Q2 negado. Que es el que se mantiene entre esta columna y esta columna. Bueno, entonces nosotros ahora tenemos... las cuatro ecuaciones de entrada de cada uno de nuestros flip-flops y lo que nos queda entonces es armar el circuito a partir de las ecuaciones que obtuvimos. Para eso voy a borrar la tabla y voy a empezar a hacer el dibujo del circuito. El circuito va a contar con cuatro flip-flops. Uno va a ser Q3, Q2, Q1 y Q0.

Los flip-flops son tipo D, que es lo que nos dice la letra. Vamos a tener D3, D2, D1. Bueno, en realidad le vamos a poner ese nombre a las salidas. Q3, Q2, Q1 y Q0. Cada uno va a tener su entrada de reloj. Y la entrada sí va a ser de 3, de 2, de 1 y de 0.

La entrada de reloj. Va a haber una señal de clock. Y entonces ahora lo que tenemos que empezar a hacer es utilizar las ecuaciones para poner los valores que espera la entrada de cada free-flop para el funcionamiento esperado. Entonces Q3 es un OR de dos ANDs.

## 00:20:13 – 00:24:50

Uno que es Q2 y otro que es Q1. Y después tenemos el propio Q3 con Q2 negado. Por eso le ponemos la negación adelante. Después Q2, la ecuación de Q2 es nuevamente un OR de dos expresiones AND negado. Que es Q3 negado, es decir que acá lleva la pelotita por Q1 negado. Q3, Q1 y después tenemos Q2 negado también. Y Q0 directo.

Esa es la entrada de Q2. Ahora vamos a ver cómo es la entrada de Q1, que es solamente un ORN. Entre Q2 y Q0 negado. Le ponemos una vez más el símbolo para invertir Q0. Y finalmente Q0 que también es un OR de Q3 negado con Q2 negado. Bien, entonces con esto completamos el circuito. Nos falta solo poner una señal de reset para darle un valor inicial. Recuerden que entonces este valor de Q3 es el mismo que aparece acá. Este valor de Q2 es el que aparece en las distintas señales.

O sea, si el cable tiene el mismo nombre, es como si fuera el mismo cable. Entonces, por dar un ejemplo de funcionamiento, en la entrada Q3 se van a presentar estos valores. Pero estos valores solo se van a transmitir a la salida cuando venga el flanco de subida en la señal de reloj. En ese momento estos valores se van a transmitir a la salida llevando a Q3 al nuevo valor que nosotros queríamos según nuestra tabla. Y lo mismo va a pasar con los otros. Lo único que faltaría es incorporarle una señal de reset que lo lleve, por ejemplo, al valor inicial 2. Entonces los flip-flops tienen dos entradas, una de preset y una de reset, de clear.

Perdón, clear lo lleva a 0, preset lo lleva a 1. Entonces en nuestro caso vamos a hacer un AND con una señal de reset. En realidad vamos a poner la señal de reset directo, que es un poco más práctico. Entonces queremos que la señal de reset me presente en la salida 0010. Que eso va a poner al flip-flop en el estado 2, que equivale al valor 2. Entonces el reset en este caso tendría que ir al 0, o sea al clear del flip-flop. Acá va el reset. En este caso también tiene que ir al reset.

En este caso el clear también va al reset. Y en este caso lo vamos a poner en la señal de preset que suele estar arriba en el dibujo. Este sería el preset. Y acá ponemos nuestra señal reset. Bueno, y con esto sí completamos el circuito del contador que pasa por los números primos. Bueno, esto es todo.
