---
id: "T03_2020_practico_04_ej07"
curso: "Arquitectura de Computadoras"
categoria: "por_tema"
tema_codigo: "T03"
tema: "Álgebra de Boole, circuitos combinatorios y memorias ROM"
tipo: "practico_2020"
anio: 2020
numero: 6
titulo: "Práctico 4, ejercicio 7 — ROM a partir de chips menores"
anuncio_docente_2020: "Práctico 4, ejercicio 7"
duracion: "00:23:03"
fragmentos: 5
subtitulos: 283
palabras: 2351
fuente_vtt: "OpenFING/Practico_2020/vtt_originales/2020_practico_04_ej07.vtt"
archivo_jsonl: "OpenFING/Practico_2020/2020_practico_04_ej07_fragmentos.jsonl"
---

# Práctico 4, ejercicio 7 — ROM a partir de chips menores (OpenFING 2020)

- **Tema:** T03 — Álgebra de Boole, circuitos combinatorios y memorias ROM
- **Tipo:** Clase práctica (2020) | **Año:** 2020 | **Duración:** `00:23:03` | **Fragmentos:** 5 | **Palabras:** 2351
- **VTT original:** `OpenFING/Practico_2020/vtt_originales/2020_practico_04_ej07.vtt` | **JSONL RAG:** `OpenFING/Practico_2020/2020_practico_04_ej07_fragmentos.jsonl`

> **Ejercicio:** numeración de la letra 2023 (Práctico 4, ejercicio 7). En el video el docente lo anuncia como "Práctico 4, ejercicio 7" (numeración del curso 2020). Ver [`README_ejercicios.md`](README_ejercicios.md).


> **Nota para agentes de IA:** Transcripción automática depurada en párrafos sin invención ni corrección académica del texto hablado. Contrastar términos técnicos contra `02_Apuntes_Teoricos/` y citar `id` + marca temporal.

## Índice de bloques (5 min)

| Bloque | Rango | Palabras | Inicio texto |
|---:|---|---:|---|
| `p001` | `00:00:01 – 00:05:02` | 449 | Tráctico 4, ejercicio 7. Ahora lo que vamos a hacer es ver cómo podemos arm... |
| `p002` | `00:05:04 – 00:10:06` | 588 | 8K por 8. Sabemos que va a tener 8 salidas, es decir, de la salida S0 a la ... |
| `p003` | `00:10:08 – 00:15:12` | 576 | D1. Lo mismo voy a hacer con cada una de ellas. Voy a poner D15 y D14 como ... |
| `p004` | `00:15:12 – 00:20:15` | 467 | ponga el output enable en cero en este chip que lo que va a hacer es que to... |
| `p005` | `00:20:16 – 00:23:03` | 271 | ponen el OE en cero, todos los chips tienen que estar deshabilitados. Acá v... |

---
## 00:00:01 – 00:05:02

Tráctico 4, ejercicio 7. Ahora lo que vamos a hacer es ver cómo podemos armar una ROM más grande a partir de ROMs más pequeñas, que es lo que plantea este ejercicio. Entonces, por un lado, nos dice que disponemos de dos ROMs de 2K por 4 bits, de una ROM de 4K por 8 bits, Y de una ROM de 1K por 16 bits. Y entonces nos pide que implementemos una ROM que tenga 8 bits de palabra. Eso quiere decir que la salida de la ROM va a ser de 8 bits. Que almacene palabras de este largo. De esta capacidad.

Y lo otro que nos pide es que maximicemos la capacidad de almacenamiento. Eso quiere decir que, integrando estos chips que nos dan... tratemos de usar todo el espacio de memoria disponible que se encuentra en esos chips. Entonces, lo primero que nos pide en la parte A es especificar entradas, salidas y el tamaño en kilobytes de la ROM a implementar. Entonces, lo primero que tendríamos que hacer es decir bueno ver cuál es la capacidad de todos esos chips juntos y ver si después cuál y en la parte de ver si los podemos acomodar para obtener la mayor capacidad posible entonces vamos a estudiar la capacidad de cada uno de estos chips el primero Son dos chips de 2K por 4 bits.

Entonces lo que tenemos es 8K bits por 2, porque son dos chips. Entonces esta memoria es capaz de almacenar 16 kilobits. 2K por 4 son los 8 multiplicado por los 2 chips, tenemos 16K. Esta es de 4, 8 por 4, 32. Entonces tenemos 32K. Y esta última es de 1K por 16.

O sea que es de 16K. Bien, entonces... La primera memoria almacena de 16 kilobits, la segunda 32 kilobits y la tercera 16 nuevamente. La memoria total es 64 kilobits. Ahora... Lo que nos dicen es que la ROM que tenemos que implementar nosotros tiene 8 bits en la salida, o sea, cada palabra es de un byte, o 8 bits que es lo mismo. Entonces, si nosotros dividimos 64 por 8, nos va a dar 8K. Entonces, la memoria más grande que podemos formar es una memoria de 8 kilobytes o de 64 kilobits.

Entonces, esto lo podemos escribir como una memoria de 8K por 8 kilobytes. O también de 2 a la 13 por 8. Siendo 8, como dijimos, el tamaño de palabra. Y 8K es la cantidad de palabras o 2 a la 13 palabras de 8 bits. Bien, esa sería la organización de la ROM. Vamos a hacer un dibujo de cómo nos debería quedar esta ROM. Es una ROM, como dijimos, de

## 00:05:04 – 00:10:06

8K por 8. Sabemos que va a tener 8 salidas, es decir, de la salida S0 a la S7. Va a tener 13 bits de direccionamiento, es decir de la dirección A0 hasta la dirección A12. Y además va a tener la entrada Output Enable que pasa la ROM a tercer estado y la entrada Chip Select. Para muchas de estas operaciones les conviene tener presente las memorias de 2 que yo las puse acá en el pizarrón, las potencias de 2, perdón, de memoria. Lo ideal es que se lo aprendan de memoria, así no pierden tiempo buscando ni calculándolo.

Es lo más práctico y les sirve muchísimo en el correr del desarrollo de esta asignatura. Entonces esta sería la ROM que queremos armar. Ahora vamos a pasar a la parte B. Yo por acá ya tengo los chips que me da la letra, que son, recuerden, dos de 2K por 4, uno de 1K por 16 y el último de 4K por 8. Y por otro lado un esquema acá muy chiquito de cómo nos tenía que quedar, cómo queremos que nos quede el resultado final. Una ROM de 8K por 8, que tiene... 8 bits de salida y 13 bits de direcciones que van desde el A0 hasta el A12.

Además de la entrada output enable y chip select que tienen que funcionar bien. Entonces, imaginen que yo agarro los chips, los dispuse espacialmente. para armar el circuito y acá punteado en violeta tienen lo que sería este chip, el que yo quiero formar, que tiene sus 8 salidas y sus 13 entradas. Bien. Entonces voy a ir viendo cómo hago con cada uno de los chips para lograr tener lo que quiero. Además, recuerden que vamos a tener la entrada de Output Enable y la de Chip Select. que también tiene que formar parte de la ROM final. Entonces, vamos a ir por la más fácil.

La ROM de 4K por 8 ya tiene la cantidad de salidas que yo necesito. y almacena 4K de información es decir que tiene 12 bits de direccionamiento que van desde la 0 hasta la 11 entonces si recuerdan la parte A vieron que en esta se almacenaban 32K y en las otras dos 16K en cada una entonces yo de alguna manera voy a poner toda la mitad de la información va a quedar en este chip y la otra mitad se va a dividir entre el chip de abajo y el de arriba Entonces, en principio, a este no lo tendría que modificar. Voy a ver el que le sigue. Por ejemplo, este de 1K por 16.

Este tiene el problema de que tenemos 16 salidas y nosotros queremos tener palabras de 8. Entonces, de alguna manera tenemos que dividir. el contenido de esta ROM para que salgan en un momento palabras de 8 y en el otro momento la mitad de palabras digamos que sean de 8 y en el otro momento la otra mitad. Para eso una de las estrategias que podemos utilizar es multiplexar la salida y según alguna dirección de control de entrada adicional elegir entre por ejemplo los valores pares y los valores impares de la salida entonces yo lo que voy a hacer es agregar para cada bit de salida una compuerta AND que a su vez, la salida de cada una de estas AND va a ser la entrada de una compuerta OR, a la cual a una va a ir D0 y a la otra va a ir

## 00:10:08 – 00:15:12

D1. Lo mismo voy a hacer con cada una de ellas. Voy a poner D15 y D14 como ejemplo adicional. Pero la idea es exactamente la misma. D14 va para una y D15 va para la otra. Y las salidas las integramos en una compuerta OR. Bien, entonces... Cada una de estas AND va a estar controlada por una entrada adicional, que yo voy a llamar, dado que esta ya tiene desde la A0 hasta la A9, voy a utilizar A10. Para controlar cuál sale, si la par o la impar.

Entonces, en una voy a poner negado. A10 negado y en el otro voy a poner A10 directo. Entonces en las impares pongo A10 negado y en las pares pongo A10 directo. Entonces cuando A10 es otra entrada, ¿vale 0? En realidad solo voy a tener en la salida los valores impares y cuando vale 1 los pares. Y a esta salida, de 16 bits de salida, ahora pasé a tener 8. Tengo que hacer esto con cada una de las parejas de bits par impar. Entonces la voy a nombrar desde S0 hasta S7. Porque pasé de 16 a 8.

Bueno, estas no las nombré, pero también las voy a nombrar S0, S1... hasta S7, dado que esta también tenía 8 bits de salida. Entonces con el valor de A10 yo controlo, como dijimos, en esta de 1K por 16, controlo la posibilidad de sacar la mitad de los datos de cada vez. Y luego en las que son de 2K por 4, en realidad acá tendría que ponerlas en paralelo de forma de que sumando las dos tenga los 8 bits que necesito entonces acá no tengo que agregarle más nada sino que nombrar las direcciones S0, S1 hasta S3 y continuar en S4 hasta S7 Esto nosotros decimos como que las pegamos, en realidad las ponemos en paralelo.

Una vez que yo fijo el valor de entrada de las direcciones en ambas, la mitad de la palabra está en uno de los chips y la otra mitad está en el otro. Entonces, ahora lo que podemos ver es que ya tenemos los chips adaptados y que obtenemos de cada uno la salida que queríamos. bueno entonces como dijimos ya tenemos los chips adaptados y lo que tenemos que hacer ahora es integrar la información de cada uno de los chips para darle forma al chip principal entonces hay varias formas de hacer esto de integrar la información una es con un or a través de compuertas es decir que unificó la salida del chip de abajo con los de arriba utilizando compuertas esa es una forma de hacerlo otra es hacer un OR cableado que es literalmente haciendo que los cables entren en contacto entre ellos y el control lo voy a hacer con las entradas de Output Enable que van a ir habilitando un chip la vez y deshabilitando el resto para que no haya cortocircuito siempre que yo opto por el orcableado que lo que voy a hacer es sólo puede haber un chip funcionando a la vez no todos entonces en este caso dado que voy a usar el output enable además el no tengo problema en usarlo en el chip de abajo y en los de arriba pero para el chip del medio tengo que hacer una adaptación que es agregarle el output enable al final porque al haber puesto este multiplexor este conjunto de compuertas aunque yo

## 00:15:12 – 00:20:15

ponga el output enable en cero en este chip que lo que va a hacer es que todas las salidas queden en tercer estado, las salidas de ese 0 a ese 7 no van a estar en tercer estado, dado que las compuertas siempre tienen un nivel lógico 0 o 1. Entonces, vamos a modificar esta salida y le vamos a agregar compuertas tercer estado 0. Todas controladas por el mismo OE. Y estas salidas de ese 0 hasta ese 7 ya están en condiciones de ser integradas con el resto. Y ahora el OE que teníamos lo vamos a poner en...

A positivo, a BCC. Eso es porque lo que va a controlar realmente la salida va a ser el OE que acabamos de generar. Entonces en este chip el OE va a quedar siempre habilitado. Y se va, lo vamos a elegir luego con las compuertas 3-state que pusimos al final. Bueno, entonces vamos a ir diagramando cómo vamos a ir eligiendo los chips. Dijimos que la mitad de los datos están abajo, entonces cuando OE... cuando A12 mejor dicho vale 1 se va a habilitar el OE de la ROM de abajo y entonces estas de arriba tienen que quedar deshabilitadas es decir que acá A12 va a ir negado y en el OE de la de arriba también va a ir negado bien esto significa que cuando la entrada 12 vale 1 solo este chip está funcionando Y estos dos chips están apagados.

Uno porque están cortadas las triestays del final y el otro porque sus salidas están deshabilitadas por el OE. Bien, ahora, cuando A12 vale 0, este chip está deshabilitado, o sea, sus salidas quedan en tercer estado. Y de estos dos, en principio, quedan los dos con... quedan las dos habilitadas pero eso no puede suceder dado que nosotros vamos a integrar las tres salidas a la vez entonces tenemos que usar otro valor que en este caso va a ser A11 para elegir entre esta ROM y los chips de arriba entonces lo que vamos a hacer es poner A11 negado arriba y A11 directo en el AND de abajo.

Entonces, si A12 vale 0, ahora lo que va a definir si se elige este chip o el de arriba va a ser A11. Si A11 vale 1, se va a elegir este de acá del medio. Si A11 vale 0, se va a elegir el chip de arriba. O sea, los dos de arriba. Bueno, entonces con eso ya uso todos los valores de entrada desde A0, A1 hasta A12. Los estoy usando para direccionar las memorias y además elegir los chips. Además, la entrada OE también tiene que estar funcional. Esto va a ser para los tres chips, es decir que si el O de afuera me

## 00:20:16 – 00:23:03

ponen el OE en cero, todos los chips tienen que estar deshabilitados. Acá vamos a poner OE, OE y OE. Por otro lado el chip select lo vamos a poner directo para cada caso. Recuerden que el chip select lo que hacía era poner en cero el valor de las salidas. Entonces, si yo tengo el OE habilitado y el chip select en cero, eso significa que estas salidas van a valer cero, estas salidas van a valer cero, por lo tanto la salida de la compuerta va a ser en cero y estas también van a ser cero.

Bueno, entonces acá ya tengo el OE funcional, el chip select funcional, todas las direcciones controlando, como decía, el direccionamiento y cuál chip va a ser elegido. Y lo único que queda es unirlos, las salidas, que en realidad yo ya por el nombre las tengo unidas. Acá vamos a tener C0, C1... hasta S6 y S7 recuerden que el poner S0 acá significa que lo voy a hacer gráfico que el cable que representa S0 efectivamente viene para acá este S0 se une al mismo cable y el S0 de la ROM de arriba forma parte de ese cable eso por haberle puesto el mismo nombre S0 lo mismo va a pasar con S1 y con S7 con todas lo hago así utilizando nombres para no tener que dibujar todos los cables voy a hacer un ejemplo más con S7 Este es el cable de S7 que se une con la salida de este chip y con esta salida.

Bien, y con eso queda finalizado el ejercicio 7 del práctico 4.
