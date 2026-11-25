---
id: "T03_2020_practico_04_ej02"
curso: "Arquitectura de Computadoras"
categoria: "por_tema"
tema_codigo: "T03"
tema: "Álgebra de Boole, circuitos combinatorios y memorias ROM"
tipo: "practico_2020"
anio: 2020
numero: 5
titulo: "Práctico 4, ejercicio 2 — ROM conversora ASCII"
anuncio_docente_2020: "Práctico 4, ejercicio 2"
duracion: "00:11:34"
fragmentos: 3
subtitulos: 139
palabras: 1078
fuente_vtt: "OpenFING/Practico_2020/vtt_originales/2020_practico_04_ej02.vtt"
archivo_jsonl: "OpenFING/Practico_2020/2020_practico_04_ej02_fragmentos.jsonl"
---

# Práctico 4, ejercicio 2 — ROM conversora ASCII (OpenFING 2020)

- **Tema:** T03 — Álgebra de Boole, circuitos combinatorios y memorias ROM
- **Tipo:** Clase práctica (2020) | **Año:** 2020 | **Duración:** `00:11:34` | **Fragmentos:** 3 | **Palabras:** 1078
- **VTT original:** `OpenFING/Practico_2020/vtt_originales/2020_practico_04_ej02.vtt` | **JSONL RAG:** `OpenFING/Practico_2020/2020_practico_04_ej02_fragmentos.jsonl`

> **Ejercicio:** numeración de la letra 2023 (Práctico 4, ejercicio 2). En el video el docente lo anuncia como "Práctico 4, ejercicio 2" (numeración del curso 2020). Ver [`README_ejercicios.md`](README_ejercicios.md).


> **Nota para agentes de IA:** Transcripción automática depurada en párrafos sin invención ni corrección académica del texto hablado. Contrastar términos técnicos contra `02_Apuntes_Teoricos/` y citar `id` + marca temporal.

## Índice de bloques (5 min)

| Bloque | Rango | Palabras | Inicio texto |
|---:|---|---:|---|
| `p001` | `00:00:01 – 00:05:01` | 498 | Ahora vamos a pasar a resolver el ejercicio 2 del práctico 4. Este ejercici... |
| `p002` | `00:05:01 – 00:09:59` | 448 | Si el carácter es una letra minúscula, hay que pasarlo a mayúscula. Y si el... |
| `p003` | `00:10:06 – 00:11:34` | 132 | Voy a grabar el valor de Y menos la diferencia entre la A minúscula y la A ... |

---
## 00:00:01 – 00:05:01

Ahora vamos a pasar a resolver el ejercicio 2 del práctico 4. Este ejercicio lo que pide es utilizar una ROM para transformar caracteres ASCII de mayúsculas a minúsculas y de minúsculas a mayúsculas. Y el resto de los caracteres deben permanecer incambiados. Entonces si vemos acá un esquema de la tabla ASCII que tiene la representación de los caracteres, vemos que cada carácter tiene asociado un valor en binario o, en este caso, en hexadecimal. Por ejemplo, la A mayúscula tiene asociado en hexadecimal el valor 41, mientras que la Z minúscula tiene asociado el valor 7a y, por ejemplo, el carácter suprimir tiene asociado el 7f. Son 128 caracteres que están representados en esta tabla.

Y el ejercicio lo que nos pide en su parte A es determinar el tamaño y la organización de la ROM y especificar el significado de sus entradas y sus salidas. Entonces, dado que vamos a almacenar 128 datos, 128 palabras, nuestra ROM va a ser de 128 caracteres. por el tamaño de palabra y cada palabra es de 7 bits entonces es de 128 por 7 la ROM que vamos a utilizar o que necesitamos para resolver esta tarea y ahora tenemos que especificar las salidas de esta ROM y las entradas entonces vamos a hacer un pequeño dibujo de la ROM lo voy a correr un poquito más a la derecha donde las salidas las vamos a marcar como S0 S1 y van hasta S6 si?

tenemos 7 bits de salida por otro lado las entradas como dijimos necesitamos direccionar 128 palabras para direccionar 128 palabras necesitamos 7 bits dado que 2 a las 7 es 128 entonces Nuestra entrada va a ir desde la dirección A0 hasta la dirección A6. También tenemos 7 bits de direcciones. O de direccionamiento. Y además nuestra ROM va a tener las dos entradas, Output Enable y Chip Select.

Entonces con esto queda resuelta la parte A del ejercicio. La parte B dice, escribí en un lenguaje de alto nivel la rutina que genere el contenido de esta ROM. Para eso lo que tenemos que hacer es barrer todas las direcciones de la ROM. Podemos tomar a la ROM como un arreglo de caracteres y barrer todas estas direcciones y en cada una de las direcciones asignar el valor correspondiente. El valor que la ROM va a tener que presentar en la salida cuando se le presente en el bus de direcciones el valor determinado. Entonces... Vamos a escribir nuestra rutina.

Generar contenido ROM. Vamos a recibir como parámetro de entrada un puntero, un arreglo de caracteres. Y entonces, como les decía, primero vamos a utilizar un FOR para barrer todas las direcciones y luego en cada una de las direcciones vamos a ver qué es lo que tenemos que grabar. Bueno, entonces, con este for, como dije, recorro las 128 direcciones. Recuerden que lo que hay que hacer es que si el carácter es una letra mayúscula, hay que pasarlo a minúscula.

## 00:05:01 – 00:09:59

Si el carácter es una letra minúscula, hay que pasarlo a mayúscula. Y si el carácter es algún otro, que no sea esos que mencioné, se tiene que mantener con el mismo valor. Y lo que podemos ver, si volvemos a la tabla ASCII, es que las minúsculas están en una posición más alta que las mayúsculas. Voy a anotar acá al costado. Por ejemplo, las direcciones de la A mayúscula es 0x41. La dirección de la Z mayúscula es 0X5A. Recuerden que el 0X lo ponemos para especificar que estamos escribiendo en hexadecimal. La A minúscula está en la posición 6, 1.

Y la Z minúscula está en la posición... 7a bueno entonces tenemos las posiciones de cada uno de los caracteres si Una forma que tenemos de pasar la A, por ejemplo, mayúscula a minúscula, es sumarle la diferencia que hay entre la A mayúscula y la A minúscula. Si yo al 41 le sumo esa diferencia, me va a dar el 61. Y lo mismo al revés, si a las minúsculas yo le resto la diferencia entre la A mayúscula y la A minúscula, me va a dar una mayúscula. Entonces justamente en el if lo que voy a hacer es decir que si la i es menor o igual que 5a y la i es mayor o igual que es 4, 1, es decir, si es menor o igual, si está en una posición menor o igual a la posición de Z y mayor o igual a la posición de A, entonces lo que sé es que estoy en el rango de las mayúsculas.

Lo que tengo que hacer es sumarle la diferencia que hay entre A mayúscula y A minúscula para llevarla a la otra posición. Entonces voy a grabar en ROM de I el valor de I más la diferencia entre la minúscula Y lo puedo escribir así, menos la A mayúscula. Puedo hacer la resta directamente de los caracteres, que sería exactamente lo mismo que hacer la resta de los valores.

0,61 hexadecimal menos 41 hexadecimal. O también lo puedo escribir en decimal. Eso es según la comodidad de cada uno. Bien, entonces, esta es una posibilidad, entonces al valor de i le sumo la diferencia. Eso quiere decir que en la rom, en la posición i se va a grabar el valor de la minúscula. Si no, si la i está entre las minúsculas, es decir que la i es menor o igual que es 07a y además es mayor o igual que la a minúscula que es 0x61.

Si se cumple esta condición lo que quiero hacer es al revés, al valor ASCII restarle la diferencia. Entonces en ROMDI

## 00:10:06 – 00:11:34

Voy a grabar el valor de Y menos la diferencia entre la A minúscula y la A mayúscula. Una vez más, los valores que presentamos acá son los que vimos que tenían los extremos del rango de las minúsculas. Y si no, si no se cumplen ninguna de estas condiciones, lo que dijimos que queremos es mantener el mismo valor que tenía. Entonces ahí hacemos ROM de Y igual Y. Bueno, y con esto cerramos el FOR. Y terminamos la carga de la ROM.

Bien, los invito a que prueben programar un código como este cargando un arreglo de caracteres con valores o puede ser un arreglo de enteros y después imprimen el resultado y pueden probar alguna de estas cosas. Bueno, entonces con esto termina el ejercicio 2 del práctico 4.
