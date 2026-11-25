---
id: "T03_2020_practico_03_ej04_ej07_ej11"
curso: "Arquitectura de Computadoras"
categoria: "por_tema"
tema_codigo: "T03"
tema: "Álgebra de Boole, circuitos combinatorios y memorias ROM"
tipo: "practico_2020"
anio: 2020
numero: 4
titulo: "Práctico 3, ejercicios 4c, 7 y 11a — Karnaugh y combinatorios"
anuncio_docente_2020: "Práctico 3, ejercicios 4C, 7 y 11A"
duracion: "00:50:37"
fragmentos: 10
subtitulos: 622
palabras: 3867
fuente_vtt: "OpenFING/Practico_2020/vtt_originales/2020_practico_03_ej04_ej07_ej11.vtt"
archivo_jsonl: "OpenFING/Practico_2020/2020_practico_03_ej04_ej07_ej11_fragmentos.jsonl"
---

# Práctico 3, ejercicios 4c, 7 y 11a — Karnaugh y combinatorios (OpenFING 2020)

- **Tema:** T03 — Álgebra de Boole, circuitos combinatorios y memorias ROM
- **Tipo:** Clase práctica (2020) | **Año:** 2020 | **Duración:** `00:50:37` | **Fragmentos:** 10 | **Palabras:** 3867
- **VTT original:** `OpenFING/Practico_2020/vtt_originales/2020_practico_03_ej04_ej07_ej11.vtt` | **JSONL RAG:** `OpenFING/Practico_2020/2020_practico_03_ej04_ej07_ej11_fragmentos.jsonl`

> **Ejercicio:** numeración de la letra 2023 (Práctico 3, ejercicios 4c, 7 y 11a). En el video el docente lo anuncia como "Práctico 3, ejercicios 4C, 7 y 11A" (numeración del curso 2020). Ver [`README_ejercicios.md`](README_ejercicios.md).


> **Nota para agentes de IA:** Transcripción automática depurada en párrafos sin invención ni corrección académica del texto hablado. Contrastar términos técnicos contra `02_Apuntes_Teoricos/` y citar `id` + marca temporal.

## Índice de bloques (5 min)

| Bloque | Rango | Palabras | Inicio texto |
|---:|---|---:|---|
| `p001` | `00:00:01 – 00:04:58` | 456 | Bueno, la idea de este video es realizar los ejercicios correspondientes al... |
| `p002` | `00:05:10 – 00:10:08` | 448 | Ahí está. Y esto es 0. Entonces f es 0. que si f es 0 lo que vamos a hacer ... |
| `p003` | `00:10:14 – 00:15:13` | 486 | Acá vale 1, ¿en dónde? En 0, 0 y 1, 0. 1, 0 vale 1. Después vale 1 en 1010,... |
| `p004` | `00:15:14 – 00:20:14` | 413 | En este caso nos da cero. Para no entreverarnos. Acá A es 0 y C es 0, 0. A ... |
| `p005` | `00:20:16 – 00:25:18` | 294 | Vamos a aplicar el complemento. El complemento. Complemento del complemento... |
| `p006` | `00:25:18 – 00:30:14` | 404 | B, C, D. Le llamamos F1 al primer circuito y F2 al segundo. Entonces en nue... |
| `p007` | `00:30:32 – 00:35:34` | 372 | Al cual nosotros le vamos a conectar el display. Entonces, ¿qué tiene nuest... |
| `p008` | `00:35:36 – 00:40:27` | 313 | Entonces, si nosotros colocamos nuestro decodificador acá, Y tenemos nuestr... |
| `p009` | `00:40:38 – 00:45:42` | 163 | En A. En B ponemos I3. En E ponemos I3. En D ponemos I3. Y en G ponemos I3.... |
| `p010` | `00:45:42 – 00:50:37` | 518 | ¿Cuándo se va a dar que nosotros vamos a querer representar esta letra? Bue... |

---
## 00:00:01 – 00:04:58

Bueno, la idea de este video es realizar los ejercicios correspondientes al práctico 3 de la edición del curso 2020, que tiene relación con los temas de álgebra de Boole, los métodos Carnot y circuitos lógicos combinatorios. En este video vamos a hacer el ejercicio 4C, el 7 y el 11A, como indica el práctico. Y bueno, vamos a arrancar primero por el 4C, así que voy a leer la letra. El ejercicio dice lo siguiente. Simplificar las siguientes expresiones booleanas utilizando mapas de Carnot. Entonces la expresión que nos da es la siguiente. Nos dice BC más DA más C.

Bueno, lo que se nos pide es minimizar esta función utilizando mapas de Carnot. Los mapas de Carnot son un método donde se busca representar esta función como una suma de productos canónicos y para ello se utiliza una cuadrilla donde cada celda de la cuadrilla representa una posible combinación de los valores de estas variables. y la idea es que al cambiar de una cuadrilla a una adyacente simplemente haya cambiado el valor de una de las variables con esto nosotros vamos a poder sistemáticamente realizar agrupaciones de estas cuadrillas en las tablas de estas celdas en las tablas y con eso vamos a poder minimizar de manera sencilla entonces en este caso nosotros tenemos cuatro variables ¿No?

Cuatro columnas. Vamos a representar en la columna vertical A y B, y en la columna horizontal C y D. ¿No? Y tenemos 0, 0, 0, 1, 1, 1, 1. Si se fijan, al avanzar en cada una de estas filas, nosotros vamos a ir cambiando solamente el valor de una variable. En este caso la A va a valer 0, la B va a valer 1. Y lo mismo hacemos con la C y la D. 0, 0, 0, 1, 1, 1, 0. ¿Está? Entonces, si nosotros nos ubicamos, por ejemplo, en esta celda de la cuadrilla, tenemos que el valor de A es 0 y el valor de B es 1, el valor de C es 0 y el valor de D es 1.

¿No? O sea, aquí... Vamos a decir A igual 0, B igual 1, C igual 0, D igual 1. Si nosotros nos movemos una casilla para la derecha, ¿qué tenemos? Tenemos que... a igual 0, d igual 1, c igual a 1, d igual a 1.

Entonces si comparamos, simplemente cambió el valor de c que pasó de 0 a 1. Si nosotros le llamamos a esto, a nuestra función, si esto es f, entonces con todo esto, ¿Qué vamos a decir? Que F es igual a... Esto nos da 0, ¿no? Porque tenemos acá... Vamos a tener... 1, 0, más... 0, más 1, 0, más... 0 más 1, 0.

## 00:05:10 – 00:10:08

Ahí está. Y esto es 0. Entonces f es 0. que si f es 0 lo que vamos a hacer nosotros es vamos a venir a nuestra cuadrilla y vamos a poner un 0 acá y así sucesivamente Vamos a ir completando toda la cuadrilla. Para aplicar la tabla, por lo general lo que hacemos es primero construimos una tabla de verdad que se llama, que es que colocamos todos los valores de A, B, C, D.

Y acá colocamos nuestro valor de F. Vamos a ponerlo así. Y vamos a hacer lo siguiente. Vamos a poner 0. Entonces terminamos de construir nuestra tabla. Este es el paso uno, por lo general, es construir nuestra tabla de verdad. Para construir nuestro mapa, primero construimos la tabla de verdad, cosa de que nosotros podamos no saltearnos ningún valor para colocar en nuestra cuadrilla. Bien, entonces vamos completando. Si ya es cero... B es cero, C es cero y D es cero, ¿no? ¿Qué es lo que tenemos nosotros?

Nos va a dar cero. ¿Está? Ponemos todos, sustituimos por cero, hacemos las cuentas en álgebra de Boole y nos da cero. Si A es uno, nuevamente cero. Con todo cero y B1 nos da cero. Con A y B1 nos da cero. Con C igual a 1 nos da 1, nos da 1, 1, 1.

No, estos 4 son 1 porque tenemos un OR con C ahí. Y estos nos pasa lo mismo. Después, en este caso que tenemos solamente a D, nos da 0. Tenemos a A y a D. 1 y 1. Y los otros dos son 0. Como tenemos este acá, nos va a dar 1. Entonces vamos a poder poner un 1 acá. Y un 1 acá, porque tenemos 1 y 1. Y después tenemos a D y a B. D y B no están nunca juntos. Si B es 1, pero C es 0, 0, 0.

Este nos da cero. Entonces lo que hacemos nosotros es construir una tabla como la que hablábamos recién. Dada esta tabla de verdad, nosotros vamos a completar una cuadrilla como esta con los cuidados que dijimos que teníamos que tener. Entonces vamos a representar A y B en las horizontales. Cero, cero, uno... Y lo que hacemos es, colocamos ahora, colocamos todos los unos que se encuentren en esta tabla, los colocamos en esta otra. O sea, por lo general, para simplificar, nosotros lo que ponemos en esta tabla, digamos, son solo los que tienen 1.

Los ceros no los ponemos, pero podríamos ponerlos así como hicimos en ese caso. Porque en realidad después lo que vamos a hacer nosotros es agrupar los 1. Entonces, en 0 vale 0.

## 00:10:14 – 00:15:13

Acá vale 1, ¿en dónde? En 0, 0 y 1, 0. 1, 0 vale 1. Después vale 1 en 1010, 1010. Y vale en 0110, 0110. Y en 1110, 1110. Después vale en 1001, 001, vale 1. Y en 1, 1, 0, 1. 1, 1, 0, 1. 0, 0, 1, 1. 0, 0, 1, 1.

Muy bien. 1, 0, 1, 1. Muy bien. 0, 1, 1, 1. 0, 1, 1, 1. Muy bien. Y 1, 1, 1, 1. 1, 1, 1. Muy bien. Una vez que pasamos de nuestra tabla los unos a nuestra grilla de Carnot, digamos, o a la cuadrícula, lo que tenemos que hacer en este caso es agrupar los unos. ¿Cómo los vamos a agrupar?

Bueno, tenemos que realizar grupos que contengan... grupos lo mayor, lo más grande posible pero que la cantidad de elementos sea una potencia de 2 o sea que vamos a poder hacer grupos de 2, de 4, de 8, de 16 de la cantidad de unos que sea mientras más mejor pero tiene que ser siempre una potencia de 2 entonces en este caso vamos a tener vamos a poder agrupar estos 8, 1 acá los vamos a poder agrupar y esto nos da una expresión que es ¿qué valores no cambian en este caso? en este caso la A y la B cambian siempre La A cambia acá y la B cambia acá o acá.

Entonces acá el que no cambia es C. Como C está en 1 vamos a colocar solamente la C. Si C hubiera estado en 0 colocamos C complemento. En este caso acá hay otro grupo. Si se fijan... ¿Por qué no agrupe todos estos 1? Porque la cantidad de 1 en ese caso no sería potencia de 2. Yo tengo que agrupar cantidad de 1 igual a potencias de 2. Entonces agrupo este 4. ¿Está? Otro error común.

Agrupar solamente estos 2 1. ¿Está? Nosotros por más que algún 1 pertenezca a otro grupo, lo podemos utilizar para agrandar un grupo que nosotros estamos formando. En este caso yo utilicé estos dos 1 para agrandar el grupo en donde se van a encontrar los 1 donde no estaban agrupados. ¿Qué logramos con esto? Bueno, acá en este cuadrado acá, ¿quién no cambia? Bueno, el valor de D no cambia y se mantiene en 1. Y el valor de... A no cambia, se mantiene en 1. ¿Está?

Entonces, una vez agrupado y sacado los términos que aporta cada grupo, tenemos que F es igual a qué? Es igual a AD más C. ¿Está? Con esta expresión... Con esta presión si quieren después lo que se puede hacer es corroborar que hayamos hecho bien la minimización. Entonces lo que hacemos en este caso, ponemos acá otra columna. Solo para aclarar, la minimización por el método Carnot llega hasta acá. Lo que vamos a hacer ahora simplemente es corroborar que lo hayamos hecho bien.

## 00:15:14 – 00:20:14

En este caso nos da cero. Para no entreverarnos. Acá A es 0 y C es 0, 0. A es 1, D es 0, C es 0, 0. C es 1, me da 1. Siempre que C sea 1, tengo este or con C acá, me va a dar 1. Entonces acá me da 0. Acá me da D es 1 y A es 1. Como tengo acá, me da 1.

D es 1, A es 0, B es A, entonces me da 0. Tengo D es 1, A es 1, me da 1. Tengo C, los siguientes 4 son 1. Como son todos iguales, podemos ver que la minimización que hicimos fue correcta. En esto consistía el ejercicio 4C. Ahora pasamos a hacer el ejercicio 7. No, el ejercicio 7 es probar que dos circuitos en la figura siguiente implementan la misma función lógica. Entonces vamos a copiar los circuitos. Tenemos el circuito 1.

Este es un circuito. Y el otro circuito es... Estos son los dos circuitos que tenemos. Vamos a probar de dos maneras distintas que son equivalentes. La primera es, vamos a ir viendo que vamos a representar cada circuito con una fórmula lógica y aplicando las distintas propiedades de Morgan, distributiva, etc. Vamos a llegar a la misma expresión. la otra forma que tenemos es construir la tabla de verdad para cada circuito entonces esto acá que tenemos es una A y B negado es lo que sale acá, acá sale A negado acá tenemos C negado y B y acá tenemos b negado negado y acá tenemos d no, entonces nosotros vamos a tener esto y vamos a tener la negación de B negado C negado D entonces vamos a tener A concatenado con que?

vamos a tener A concatenado con B negado C negado todo esto Esta es la fórmula que sale de acá. Y algo similar vamos a tener acá. Vamos a tener la negación. De la negación de un OR. ¿No? ¿Y qué es lo que vamos a tener? Acá vamos a tener A y B.

Acá vamos a tener B negado. Y acá vamos a tener D. Y acá vamos a tener D. Y acá vamos a tener... C y D y acá vamos a tener A B. Entonces nosotros acá tenemos A B, tenemos B negado D y tenemos C D. Fenómeno. Entonces aplicando propiedades lo que vamos a hacer es llegar a la misma fórmula.

¿Cómo hacemos? Bueno, arranquemos por esta.

## 00:20:16 – 00:25:18

Vamos a aplicar el complemento. El complemento. Complemento del complemento. Entonces ¿qué nos queda? Nos queda que esto es igual a que AB... más B negado D, más CD. ¿Qué es lo otro que podemos hacer acá? Si nosotros aplicamos distributiva, Nos queda AB más D por denegado más C.

Acá lo que llegamos es a esta función aplicando primero el complemento del complemento y después la distributiva. En este caso lo que vamos a hacer aquí para quitar este complemento de acá, vamos a aplicar de Morgan. Entonces tenemos que esto es AB negado negado más O sea, OR la negación de que de B complemento complemento por AND D. ¿Está? Si aplicamos acá el complemento el complemento que es lo que tenemos, tenemos acá ab más el complemento de bs por t y acá aplicamos demorgan Y lo que obtenemos es AB más...

Acá tuve un error, que es que me comí una negación ahí. Acá nos queda una negación. Entonces... acá nos queda así y acá no hay que aplicar demorgan ahí nos va a quedar negado complemento y acá tenemos b negado y c entonces lo que hacemos esto es así acá aplicamos de Morgan y nos queda más Acá nuevamente aplicamos el complemento.

Y nos queda AB más... Bueno. Si se fijan, llegamos a dos expresiones que son idénticas. Y por lo tanto podemos decir que los circuitos son equivalentes. Ahora, tenemos las dos expresiones idénticas, los circuitos son equivalentes. La segunda forma de ver que son equivalentes es construyendo una tabla de verdad. O sea, construir una tabla de verdad que muestre que para todas las combinaciones de A, B, C y D, la salida siempre es la misma.

Entonces nosotros tenemos que construir una tabla con A...

## 00:25:18 – 00:30:14

B, C, D. Le llamamos F1 al primer circuito y F2 al segundo. Entonces en nuestra tabla vamos a poner F1 y F2. Y bueno, para cada combinación de valores de A, B, C y D, vamos a encontrar un valor para F1 y un valor para F2. ¿Está? Según los circuitos que nosotros tenemos planteados. ¿Y qué hacemos con eso? Si las columnas F1 y F2 son iguales, bueno, el circuito es equivalente.

Este ejercicio era el 4C, este ejercicio era el 7. ¿Está? Y la idea ahora es pasar a hacer el ejercicio 11A. El ejercicio 11A trata de, con circuitos combinatorios, con un decodificador. Vamos a repasar un poco qué es. Vamos a leer la letra primero y luego vamos a... Lo que dice la letra es, se desea implementar un display de 7 segmentos. Para entradas en el rango entre 0 y 9 se debe desplegar el dígito correspondiente. En otro caso se debe desplegar una letra, la E de error. Las salidas son 7 valores que corresponden a cada uno de los segmentos.

Un segmento se enciende cuando se pone un 1 en la entrada correspondiente. Entonces lo que nos pide el ejercicio 11a dice construir el decodificador 7 segmentos utilizando un decodificador y unas compuertas OR. El display 7 segmentos es simplemente una cajita que tiene 7 segmentos. Y los nombra de la siguiente manera. ABC. Y tiene acá las entradas. Lo que nos dice la letra es que si entra un 1 en la A se va a encender el segmento A.

Si entra un 1 en la B se va a encender el segmento B. Y así. Entonces nosotros lo que tenemos que ir formando son encendiendo los distintos segmentos para que formen determinados números entre 0 y 9. ¿Qué más nos dice la letra? Bueno, nos dice que tenemos un decodificador con 4 entradas. El decodificador va a tener... Dijimos que tiene 4 entradas. No. X, Y, Z, W. No.

¿Cuántas salidas tenía un decodificador de 4 entradas? 2 a la 4. ¿Está? Entonces tenemos la entrada I0, I1 hasta la I15. Este es nuestro decodificador. que acá va a ir un conjunto de compuertas OR como explica la letra que se van a conectar a las entradas del display 7 segmentos y se van a encender los distintos segmentos.

Esto se llama un display de 7 segmentos. Lo que nosotros queremos construir es esto.

## 00:30:32 – 00:35:34

Al cual nosotros le vamos a conectar el display. Entonces, ¿qué tiene nuestro decodificador? Nuestro decodificador va a tener... Vamos a hacerlo lo más grande posible. Este es nuestro decodificador. Tenemos como dijimos, tenemos cuatro entradas. X, Y, Z, W. Tenemos un decodificador. Y con puertas OR. ¿Y qué salidas tenemos? Tenemos salida A, B, C, D, E, F, G. La idea de este ejercicio es entender en qué momento se prende cada segmento.

Si nosotros hiciéramos una tabla, Tenemos el número y el segmento. Tenemos el 0, el 1, el 2, 3, 4, 5, 6, 7, el 8, el 9. Estas son las cosas que nosotros queremos representar. Y tenemos la E. ¿Qué segmentos necesitamos para el 0? Necesitamos la A, la C, la B, la F, la G y la G. Entonces el segmento que necesitamos es A, B, C, E, F, G. Para el 1, la B y la E, ¿no?

Para el 2, necesitamos la A... B, D, F y la G. Para el 3. A, la B, la E, la D y la G. Para el 4 necesitamos la C, la D, la B y la E. Para el 5. La A, la C, la D, la E y la G. Para el 6 necesitamos la A, la C, la D, la E, la F y la G.

Para el 7 necesitamos la A, la B y la E. Para el 8, todos. Y para el 9... Y la E es la A, la C, la D, la F y la G. Entonces, si nosotros queremos representar estas cosas, tenemos que aprender estos segmentos. Además... Pueden entrar números que no son representables en nuestro segmento y todos ellos en esos casos vamos a querer representar la E. Si se acuerdan cómo funciona el decodificador. El decodificador lo que tiene es cada... según la combinación binaria de las entradas que tiene las asocia con el índice de la salida.

Y en la salida que corresponda al índice que indican las entradas, sale 1 y en el resto salen todas 0. Entonces, por ejemplo, si X, Y, Z y W son 0, Y0 va a salir en 1 y el resto de las salidas van a salir en 0.

## 00:35:36 – 00:40:27

Entonces, si nosotros colocamos nuestro decodificador acá, Y tenemos nuestra salida. Cuando nos ingresa el cero va a salir y cero en uno y todo el resto en cero. Entonces nosotros vamos a querer prender estos segmentos. Nos ingresa el 0, 0, 0, 0. La salida que sale en 1 es la I0 y el resto salen todas en 0. Entonces solamente con I0 nosotros queremos prender estos segmentos. Entonces la salida que le vamos a dar a estos segmentos va a ser un OR en donde I0 va a estar presente. Entonces acá vamos a poner I0 en A, en B, I0...

Vamos a hacer así, solo para tener una bien hecha. Y acá hacemos lo mismo. En A, en B, en C, en D no, en E y en T. Y colocamos la salida en I0. Lo mismo vamos a tener que hacer con todas las salidas hasta llegar a la I9. Entonces vamos a tener que tener... El I0 se va a encontrar en todas esas, el I1 va a estar en B y en E. I1... El I2 va a estar en AB. En D.

En F. Y en... vamos a ir vamos a corregir este acá y acá hacemos lo mismo bueno vamos a ir acomodando perdón entonces el I0 nos queda ahí y acá poníamos el I2 el I0 nos quedaba en A en B nos quedaba I0 en C nos quedaba I0 En E nos quedaba I0. En F y en G.

En 1 después teníamos I1, teníamos en B y en E. Entonces tenemos I1 y en E tenemos I1. Y después tenemos... Y seguimos, ¿no? O sea, vamos colocando acá I2 en A. En B ponemos I2. En D ponemos I2. En F ponemos I2. Y en G ponemos I2. Luego lo mismo hacemos con 3, ¿no? Ponemos en... I3 lo ponemos en A.

## 00:40:38 – 00:45:42

En A. En B ponemos I3. En E ponemos I3. En D ponemos I3. Y en G ponemos I3. Entonces cada vez que algún I se coloque en 1, gracias a las compuertas OR, los correspondientes salidas del display se van a poner en 1. Formando la letra que nosotros queremos.

Y vamos con I4 que es C. I4 va en C. D. B. E. Después I5 en AC. I5. I5. D. 5. En 6 va en... Y6. Y6. Y6.

Y6. El 7 va en A. vamos a ponerle acá en B y en E el 8 va en 8 en A, en B en C y el 8 y el 9 va en el 9 va en la A, vamos a agrandar acá la A un poquito y 9 y seguimos A, B 9 en C 9 en D y 9 y en E Y 9.

Y bueno, y ahora lo que nos queda es colocar el error o la letra error.

## 00:45:42 – 00:50:37

¿Cuándo se va a dar que nosotros vamos a querer representar esta letra? Bueno, esta letra nosotros la vamos a querer representar cuando aquí nos ingrese un número que sea superior al 9. Y por tanto, ¿no? Desde la salida... Y 10... a la salida I15 del decodificador, nosotros la vamos a poner en un OR, que va a indicar que es nuestra salida de error. Y cuando se enciende la salida de error, nosotros tenemos que encender los bits, las letras que corresponden en este caso. Acá cuando está la A va a haber una I de error.

¿No? Porque si queremos representar la E tenemos que hacer salir un 1 por la A. Por la C. Por la D. Por la F. Y bueno, esto es lo que nos pide. Repasando. Nosotros tenemos un display 7 segmentos que se compone por 7 segmentos con los cuales vamos a encender para representar alguna salida.

A cada segmento le corresponde una entrada al display, que es la A, B y C, que son las salidas del circuito que nosotros queremos construir. ¿Cuál es ese circuito? El decodificador 7 segmentos, que es el nombre que le pone la letra. ¿Con qué lo vamos a construir? Con un decodificador de 4 entradas y con puertas OR. Y con puertas OR. Fenómeno. Ahora, nuestro circuito se va a esta caja, donde tiene cuatro entradas y las salidas que se van a conectar al display.

Para las entradas del 0 al 9, nosotros queremos que las salidas correspondientes a cada segmento estén prendidas o apagadas según lo que queramos representar. Por ejemplo, con el 0 vamos a encender la A, la B, la C, la E, la F y la G, que son estas que colocamos acá. Con el 1 vamos a encender la B y la E y así. Por lo tanto, la construcción del circuito para la salida A va a ser un OR de todas las señales que nos indican que ingresó alguno de los números que tenga al segmento A. El 0, el 2, el 3, el 5, 6, 7, el 8, el 9 o incluso que haya habido un error.

Entonces La A es un OR de todas esas señales, que son simplemente las salidas del decodificador. Cuando entra el 0, el decodificador saca un 1 en I0. Entonces, si hay un 1 en I0, nosotros queremos que esté prendido el segmento A. Y por lo tanto, I0 se conecta a través de una compuerta OR con la salida A. Lo mismo con el 2, el 3 y así sucesivamente. Entonces nos quedan estas compuertas donde para cada salida se conecta un OR al cual tiene conectados todas las salidas del decodificador que corresponden al número que ingresó en la entrada de nuestro circuito para el cual se necesita el segmento que queremos identificar.

Y bueno, esta es la parte A. Con esto terminamos en realidad el práctico 3. Después la parte B de este ejercicio es hacerlo utilizando mapas de Carnot y minimizando las expresiones. Nada, dejamos por acá y nos vemos en el siguiente práctico.
