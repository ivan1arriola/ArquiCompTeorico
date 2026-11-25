---
id: "T02_2020_practico_01_ej04"
curso: "Arquitectura de Computadoras"
categoria: "por_tema"
tema_codigo: "T02"
tema: "Representación de datos y codificación"
tipo: "practico_2020"
anio: 2020
numero: 2
titulo: "Práctico 1, ejercicio 4 — Enteros con signo en 16 bits"
anuncio_docente_2020: "Práctico 1, ejercicio 2"
duracion: "00:33:20"
fragmentos: 7
subtitulos: 433
palabras: 2551
fuente_vtt: "OpenFING/Practico_2020/vtt_originales/2020_practico_01_ej04.vtt"
archivo_jsonl: "OpenFING/Practico_2020/2020_practico_01_ej04_fragmentos.jsonl"
---

# Práctico 1, ejercicio 4 — Enteros con signo en 16 bits (OpenFING 2020)

- **Tema:** T02 — Representación de datos y codificación
- **Tipo:** Clase práctica (2020) | **Año:** 2020 | **Duración:** `00:33:20` | **Fragmentos:** 7 | **Palabras:** 2551
- **VTT original:** `OpenFING/Practico_2020/vtt_originales/2020_practico_01_ej04.vtt` | **JSONL RAG:** `OpenFING/Practico_2020/2020_practico_01_ej04_fragmentos.jsonl`

> **Ejercicio:** numeración de la letra 2023 (Práctico 1, ejercicio 4). En el video el docente lo anuncia como "Práctico 1, ejercicio 2" (numeración del curso 2020). Ver [`README_ejercicios.md`](README_ejercicios.md).


> **Nota para agentes de IA:** Transcripción automática depurada en párrafos sin invención ni corrección académica del texto hablado. Contrastar términos técnicos contra `02_Apuntes_Teoricos/` y citar `id` + marca temporal.

## Índice de bloques (5 min)

| Bloque | Rango | Palabras | Inicio texto |
|---:|---|---:|---|
| `p001` | `00:00:01 – 00:05:03` | 429 | Bueno, la idea del video que estamos filmando en realidad es para sustituir... |
| `p002` | `00:05:04 – 00:10:05` | 390 | Porque está el 0 ahí. Y tenemos después el y va a ser mayor o igual al nega... |
| `p003` | `00:10:10 – 00:15:12` | 394 | Entonces venimos acá y tenemos 2 a la 1, 2 a la 2. 2 a la 3 y 2 a la 9. Bie... |
| `p004` | `00:15:12 – 00:20:12` | 451 | Y luego a este lo representamos en binario. En eso consiste esta representa... |
| `p005` | `00:20:13 – 00:25:04` | 195 | hasta 2 a la 16 menos 1 menos 4096. Fenómeno. Esto que me da, me da 6.565.5... |
| `p006` | `00:25:15 – 00:30:24` | 409 | Y entonces tenemos acá. Bueno, y esa es la representación de el menos 3264.... |
| `p007` | `00:30:24 – 00:33:20` | 283 | El menos 2 es... 1, 0, 1 y el 3 es 1, 0, 0. El 0, bueno está el 0, si lo co... |

---
## 00:00:01 – 00:05:03

Bueno, la idea del video que estamos filmando en realidad es para sustituir un poco la realización del ejercicio del práctico 1. Que nada, básicamente va a consistir en un repaso teórico de los conceptos que están detrás del ejercicio. Digamos que necesitamos para hacer el ejercicio y luego vamos a ir a medida que vamos repasando eso, vamos a ir resolviendo el ejercicio. Este práctico es sobre representación interna de datos, detección y corrección de errores. Básicamente el ejercicio que vamos a hacer nosotros es sobre representación interna de datos. Y bueno, nada, así que ahora la idea un poco, o sea, lo voy a leer y vamos a ir viendo qué necesitamos para resolver el ejercicio.

Así que ya empiezo. Ejercicio 2. Representar los números decimales 524 y menos 3264 en los siguientes formatos de enteros con signo de 16 bits. En valor y signo, en desplazamiento y en complemento a 1. bueno vamos a ir viendo en realidad el ejercicio que nos piden es el 2 y tenemos 16 bits y tenemos que representar el 524 y el Menos 3.000, era 3.264. Bueno, lo que nos pide el ejercicio en primer lugar es representarlo con valor y signo.

Entonces, bueno, la parte de ahí es valor y signo. Para realizar esta representación en realidad primero tenemos que ver el signo del número que queremos representar. Porque dado una cantidad N de bits. Si nosotros tenemos N bits. Tenemos N bits. El valor y signo lo que nos dice es tomamos un bit para el signo. Esto es lo que quiere el bit. Con este bit vamos a representar el signo. Entonces aquí vamos a utilizar el 0 cuando es positivo y el 1 cuando es negativo.

¿Está? Esto es lo que significa este bit. Y con el resto de los bits. Con los n-1 bits restantes. n-1 bits. Representamos el valor absoluto. Valor absoluto. representado en binario, en base 2. Entonces, bueno, en esto consiste la representación de valor y signo. Tomamos un bit para el signo y n menos un bit para el valor absoluto del número que deseamos representar.

Bien. ¿Qué cosas podemos ver aquí? Bueno, en primer lugar, que la cantidad de números que nosotros podemos representar con esta representación es... Si tenemos el número que nosotros queremos representar como n. n es el número que nosotros queremos representar. Va a ser menor o igual al positivo más grande. ¿Cuál es el positivo más grande? El mayor valor absoluto que nosotros podemos representar. Que es 2 a la n menos 1 menos 1.

## 00:05:04 – 00:10:05

Porque está el 0 ahí. Y tenemos después el y va a ser mayor o igual al negativo con mayor valor absoluto. O sea que es negativo. ¿Está? Este es el rango representable. Vamos a ponerle rango. Ese es el rango que nosotros podemos alcanzar. Algunas cuestiones más. Vamos a poner un ejemplo. Para poner un ejemplo en realidad vamos a determinar n igual 3.

Si n es igual a 3. Con n igual 3 nosotros tenemos, por ejemplo, podemos representar... Bueno, n igual 4, perdón. Ponemos el signo y tenemos... Este es... El valor absoluto. Este es el signo. Entonces la cantidad de números que nosotros vamos a poder representar va a ir de 2 a la 4 menos 1. Que es 2 a la 3. 8 menos 1.

Vamos a representar. 8 menos 1 negativo, menor o igual a n, menor o igual a 8 menos 1. Entonces esto es n menor o igual a 7, igual a menos 7. Bien, ¿está? Esto es un ejemplo por ejemplo con n igual 4. ¿Está? ¿Qué cosas vemos como una posible desventaja? Bueno, en realidad acá hay una complicación que después se traslada a la forma en que nosotros hacemos operaciones, que tenemos que tener en cuenta.

Es que el cero tiene dos representaciones. Y las representaciones para realizar las operaciones aritméticas no se complejizan un poco los algoritmos porque hay que interpretar los bits. No puedo trabajar directamente con la representación. En esta representación, ¿cómo nos quedaría representados los números? El 524, por ejemplo. Tenemos 16 bits. ¿No? Tenemos 16 bits. 1, 2, 3, 4, 5, 6, 7, 8, 9... Tenemos 16 bits. Y vamos a querer representar el 524 y el menos 3264.

Bien. Y vamos a marcar acá nuestra... Acá vamos a poner el signo. y acá el valor absoluto 524 como dijimos en esta parte el signo si es positivo es 0 y si es negativo es 1 Por lo tanto, nuestra representación nos queda.

En la parte del signo, como es positivo, ponemos 0. Como es negativo, ponemos 1. Después tenemos que representar el valor absoluto en binario. Entonces, el 524 no es potencia de 2. Sin embargo, lo podemos escribir. 524 es igual... A 512 más 8 más 4. Y esto es 2 a la 9, 2 a la 3, 2 a la 2.

## 00:10:10 – 00:15:12

Entonces venimos acá y tenemos 2 a la 1, 2 a la 2. 2 a la 3 y 2 a la 9. Bien, esta es la representación del 524 en valor absoluto. El 3.246 ya representamos el signo y ahora queremos representar el valor absoluto. 3.264. Lo podemos ver como 2.048 más 1.024 más... Esto acá son 3.072 más 128.

Y acá tenemos que es... 2048 más 1024 más 128. Esto nos da... 86, 0, me llevo 2. ¿Está? Y ahora 64, que es... 64. Bueno, bueno. No, y esto acá es... 2 a la 11, 2 a la 10, tenemos que son 2, 4, 8, 16, 32, 64, 2 a la 6, 2 a la 7, 6, 7.

Entonces, venimos acá y decimos, bueno, a la 0... 2 a la 6, 2 a la 7, 2 a la 10, 2 a la 11. A ver, 1, 2, 3, 4, 5, 2 a la 6, 2 a la 7, 2 a la 10, 2 a la 11. Fenómeno. Entonces, esta es la representación en valor absoluto y signo de aquellos números. Si quieren, le podemos poner acá el n, que es lo que nosotros queremos representar. Y ahí tenemos los bits.

Si podemos poner acá el... Bit 0, bit 1, hasta bit 14 y el bit 15. Bien, esta es la representación en valores absolutos y signos. Solo de repaso, agarramos la cantidad de bits que nos dicen que tenemos, tomamos uno para el signo, el resto queda para el valor absoluto del número que queremos representar y con eso podemos ya construir la representación. Qué desventaja tenía esto? Bueno, que esto no nos permite trabajar directamente con la representación para realizar las operaciones y que el cero tiene dos representaciones.

Bien, entonces, además de valor absoluto y signo, la siguiente representación es la de desplazamiento. Bueno, la representación por desplazamiento corresponde a una especie de corrimiento de los números que yo quiero representar según un desplazamiento de dado. En la realidad del ejercicio no nos dan el desplazamiento, lo vamos a elegir nosotros. Pero por lo general nos dicen, bueno, con este desplazamiento queremos que representes estos números. ¿En qué consiste esta representación? ¿Este corrimiento?

Bueno, nosotros vamos a tomar el número que nosotros queremos representar, ¿no? Con n, en este caso. Lo vamos a correr con el desplazamiento d. Realizamos este corrimiento.

## 00:15:12 – 00:20:12

Y luego a este lo representamos en binario. En eso consiste esta representación. Tomamos el número que queremos representar, le aplicamos el corrimiento, que es según ese desplazamiento D, y luego lo representamos en binario con los bits que tenemos. Supongamos que tenemos n igual 3 y queremos representar estos números. Lo que hacemos es, como dijimos, aplicamos el desplazamiento que lo vamos a poner en 4. Yo elegí 4 simplemente para representar 4 positivos y 4 negativos y el 0, pero el desplazamiento podríamos haber elegido otra cosa.

Esto. ¿Qué significa? Aplicamos el desplazamiento. En realidad con el primero vamos a tener 0, vamos a tener 1, 2, 3, 4, 5, 6, 7 y 8 desplazamientos. Y entonces la representación en binario, ¿cómo va a ser? Va a ser 000, 001, 010, 011, 100. Y con este... No lo puedo representar. Este no lo vamos a poder representar. ¿Por qué? Porque nuestra representación nos permite representar una cantidad de números igual a 2 a la n menos 1.

¿Qué pasa? En este caso 2 a la n es 8 menos 1. Vamos a representar hasta 7 números. O sea, vamos a representar hasta... Perdón. Esta representación nos permite representar 2 a la n números, incluyendo el 0. O sea que vamos a ir hasta 2 a la n menos 1 menos el desplazamiento... Más d. Acá es donde se ve el corrimiento. Si nuestro desplazamiento fuera 0, vamos de 0 hasta 2 a la n menos 1.

Si nuestro desplazamiento es mayor a 0, vamos a ir de menos d hasta 2 a la n menos 1 menos d. En este caso vamos a ir desde menos 4... Hasta 2 a la 3, menos 1, menos 4. Y esto es 8 menos 1 menos 4, 3. Vamos a ir desde menos 4, menor o igual a n, menor o igual a 3. ¿Está? Porque, bueno, está. Esto es lo que podemos hacer.

Y en este caso el 8 nos quedó sin representar porque no pudimos. Bien. ¿Cómo representamos estos números? Bueno, nosotros tenemos 16 bits. ¿Está? Tenemos 16 bits. Y tenemos que representar el 524 y el... menos 3.264. Bueno, en realidad acá en este ejercicio no nos dan el desplazamiento a nosotros, o sea que lo vamos a elegir como nosotros queramos. Yo lo que voy a hacer va a ser elegir un desplazamiento que me sirva para representar los dos números.

Y lo que voy a decir es, el desplazamiento lo voy a elegir como, en este caso va a ser la primera potencia de 2 que sea superior a 3.264, que es 4.096. Entonces si yo elijo, mi desplazamiento es 4096, mi representación va desde menos 4096

## 00:20:13 – 00:25:04

hasta 2 a la 16 menos 1 menos 4096. Fenómeno. Esto que me da, me da 6.565.536 menos 1 menos 4.096. Es decir, que es menor o igual a 61.439. Entonces con esto, entre estos dos, abarco los dos números que tengo y puedo representarlos tranquilamente. ¿Y cómo hago?

Bueno, entonces arranco. Tengo el 524. ¿No? ¿Qué es lo que tengo que hacer? Tengo que aplicarle el desplazamiento. Son... 4 más 4096, que esto es igual a 0, 10, 6, 4620. Y a esto lo tengo que representar en binario, ¿no? Entonces 4620 es igual a 4096 más 512.

Esto me da... Más 4. ¿Y esto qué es? Esto es 2 a la 12, 2 a la 9... 2 a la 2. Bien, entonces, ¿qué es lo que hacemos? Tenemos que es 2 a la 2. 2, 2 a la 3. Bien, esta es la representación del 524 y el 3000.

Ahora hacemos menos 3264, que es menos 3000. ¿Y esto qué es? Esto acá nos da... 332 es igual a 512 más me faltan 320 son 256 tengo acá Y acá le tengo que sumar...

Más 64. ¿Está? Entonces, con esto, esto es... 9...

## 00:25:15 – 00:30:24

Y entonces tenemos acá. Bueno, y esa es la representación de el menos 3264. Como decíamos, la representación del positivo es mayor que la negativa en binario. Esto lo podemos ver acá. Nuevamente, el proceso de representación es el siguiente. Tomo el número que quiero representar. Si está dentro del rango de valores que yo puedo representar. Para representarlo lo que hago es le sumo mi desplazamiento. Y a ese valor absoluto lo represento en binario.

Como dijimos, el 0 tiene una sola representación. En caso de que caiga en este rango de valores. Y el algoritmo de operaciones... se modifica y se complejiza debido a la suma del desplazamiento. Bueno, la parte 3 en lo que consiste es en hacer la representación en complemento 1. Y esta representación implica lo siguiente. Nosotros tenemos n bits, con n bits tenemos que los positivos se representan en base 2 y los negativos se representan como el complemento de su valor absoluto representado en base 2.

En esto consiste la representación en complemento 1. ¿Cuál es el rango de números que nosotros vamos a poder representar? Bueno, va a estar dado según la cantidad de bits que nosotros tenemos y vamos a tratar de representar, bueno, vamos a tener números negativos y los números positivos. Ese va a ser el rango de valores que nosotros vamos a poder representar dado un n. Y acá lo importante es ver que no se mantiene el orden. Eso lo vamos a ver ahora con un ejemplo para n igual 3.

Y que el 0 tiene dos representaciones nuevamente. Si nosotros tenemos n igual 3. O sea, tenemos 3 bits. vamos a tener ¿qué vamos a tener? vamos a tener un rango de valores igual a 2 a la 3 2 a la 3 menos 1 menos 1 ¿no? o sea que vamos a tener 2 a la 2 4 menos 1 vamos a ir a 3 y acá nuevamente vamos a tener menos 3 Este va a ser el rango de valores que nosotros vamos a poder representar. Y si los escribimos acá.

Ponemos menos 3. ¿Cómo lo representamos? Bueno. Los que son positivos... se representan en base 2. Entonces tenemos el 0, 0, 1, 0, 1, 0 y el 0, 1, 1. Los que son negativos se representan como el complemento de su valor absoluto representado en base 2. Entonces el menos 1 es el complemento del 1, que es 1, 1, 0.

## 00:30:24 – 00:33:20

El menos 2 es... 1, 0, 1 y el 3 es 1, 0, 0. El 0, bueno está el 0, si lo contamos entre los positivos vamos a representarlo como 0, 0, 0. O su representación podemos representarlo de esta manera también. Y el 1, 1, 1. El 0 tiene dos representaciones. Y bueno, como se ve acá en la tabla, por ejemplo, nosotros no estamos manteniendo el orden, porque el 1, 0, 0 en binario es mayor que el 0, 1, pero el menos 3 no es mayor que el 1.

Bueno, ¿y cómo hacemos con los números que nos dijeron? Bueno, el 524 lo representamos como el valor absoluto en binario. Esto es simplemente de la misma forma que en valor absoluto y signo. y si se acuerdan de la parte 1 nosotros teníamos que 3264 en binario era Bien, esta era la representación del valor absoluto de menos 3264 en binario. Teniendo esta representación, que la pueden sacar de la parte 1, tenemos que hacerle el complemento a esta representación.

Entonces nos queda un 3, 4, 5. El complemento de todos estos ceros, el complemento del 1, el complemento del siguiente 1, de los otros dos ceros, los dos 1, y son 5 y 1. Bien, y esta es la representación del 3264 en complemento a 1, como nos indican las notas. En esto consistía el ejercicio 3. 2 del práctico 1, tomamos los dos números que nos daban, los 16 bits, e hicimos las representaciones en valor absoluto y signo, en complemento a 1 y en desplazamiento.

Y bueno, el próximo video será de los ejercicios correspondientes al práctico 2. Así que esto es todo por ahora. Hasta luego.
