---
id: "T07_2020_practico_07_ej05"
curso: "Arquitectura de Computadoras"
categoria: "por_tema"
tema_codigo: "T07"
tema: "Microprocesador 8086 y ensamblador"
tipo: "practico_2020"
anio: 2020
numero: 10
titulo: "Práctico 7, ejercicio 5 — Suma de vector con acarreo (8086)"
anuncio_docente_2020: "Práctico 8, ejercicio 5"
duracion: "00:19:55"
fragmentos: 4
subtitulos: 259
palabras: 2013
fuente_vtt: "OpenFING/Practico_2020/vtt_originales/2020_practico_07_ej05.vtt"
archivo_jsonl: "OpenFING/Practico_2020/2020_practico_07_ej05_fragmentos.jsonl"
---

# Práctico 7, ejercicio 5 — Suma de vector con acarreo (8086) (OpenFING 2020)

- **Tema:** T07 — Microprocesador 8086 y ensamblador
- **Tipo:** Clase práctica (2020) | **Año:** 2020 | **Duración:** `00:19:55` | **Fragmentos:** 4 | **Palabras:** 2013
- **VTT original:** `OpenFING/Practico_2020/vtt_originales/2020_practico_07_ej05.vtt` | **JSONL RAG:** `OpenFING/Practico_2020/2020_practico_07_ej05_fragmentos.jsonl`

> **Ejercicio:** numeración de la letra 2023 (Práctico 7, ejercicio 5). En el video el docente lo anuncia como "Práctico 8, ejercicio 5" (numeración del curso 2020). Ver [`README_ejercicios.md`](README_ejercicios.md).


> **Nota para agentes de IA:** Transcripción automática depurada en párrafos sin invención ni corrección académica del texto hablado. Contrastar términos técnicos contra `02_Apuntes_Teoricos/` y citar `id` + marca temporal.

## Índice de bloques (5 min)

| Bloque | Rango | Palabras | Inicio texto |
|---:|---|---:|---|
| `p001` | `00:00:00 – 00:05:00` | 397 | Buenos días. Hoy vamos a hacer el ejercicio 5 del práctico 8. Les voy a lee... |
| `p002` | `00:05:00 – 00:09:57` | 544 | vector, ir acumulando en suma, voy sumando el contenido de cada uno de los ... |
| `p003` | `00:10:01 – 00:15:01` | 492 | Que arranca en 0. Pongo en 0 SI. Y acá como comentario voy a decir que SI e... |
| `p004` | `00:15:05 – 00:19:55` | 580 | con 2048. ¿Por qué 2048? Porque en vez de irme moviendo de uno en uno, me v... |

---
## 00:00:00 – 00:05:00

Buenos días. Hoy vamos a hacer el ejercicio 5 del práctico 8. Les voy a leer la letra primero. Tengan siempre presente tener a mano la cartilla de 8086, que les va a servir de guía para poder, cuando tienen que compilar, ensamblar un programa, tener bien presente las instrucciones. El ejercicio dice implementar una rutina que sume en orden ascendente los elementos de un vector de 1024 palabras ubicado a partir de la etiqueta vector y retorne en AX la posición del sumando en el cual ocurre acarreo. Si no se produce acarreo al finalizar la suma se verá retornar el valor 0. Considere que cuando la rutina es invocada vector está apuntado por AX.

ESBX o sea que nosotros tenemos en la memoria en algún lugar está mapeado ES a un segmento de 64 kilobytes y en ESBX comienza el vector de elementos. Entonces acá va a estar vector de 0, luego vector de 1 y así sucesivamente.

En este mapita de memoria las direcciones altas las estoy poniendo arriba y las direcciones bajas de memoria las estoy poniendo abajo. Así que esto sigue así hasta llegar a vector de 1023. Como Como está hablando de palabras, esto quiere decir que cada elemento de vector ocupa 2 bytes. O sea que si acá bx tenía cierto valor, por ejemplo 0x100, vector d1 está en 0x102. Y así sucesivamente. Porque cada elemento ocupa dos bytes.

Entonces, para resolver este problema, lo primero que tenemos que hacer es escribir la rutina en alto nivel. Y luego, el segundo paso va a ser ensamblar esto y pasarlo a Assembler de 8086. Teniendo en cuenta que el programa ensamblado tiene que ser una compilación bastante automática del programa de alto nivel. O sea, no vale hacer una solución en alto nivel y luego cuando lo pasamos a assembler escribimos otra solución totalmente distinta. Bien. Así que bueno, en alto nivel. Vamos a abrir por acá la pantalla.

Yo lo que tengo es un arreglo vector en 1024 palabras y tengo una rutina que voy a implementar que se llama ejercicio 5 le voy a poner que retorna el índice del vector donde ocurre acarreo bien así que para eso voy a precisar ir acumulando en alguna variable y luego voy a tener una posición entonces Lo que tenemos que hacer básicamente es ir iterando desde el primer elemento del

## 00:05:00 – 00:09:57

vector, ir acumulando en suma, voy sumando el contenido de cada uno de los elementos del vector, hasta que dé acarreo. Cuando da acarreo devuelvo la posición, el índice en el cual se produjo el acarreo. Si no ocurrió acarreo cuando terminé las 1024 sumas, en ese caso retorno cero. Así que eso, tenemos muchas maneras de hacerlo, pero por ejemplo lo puedo hacer con un bucle que dice suma. Le sumo la posición y décima. del vector y ahora acá en alto nivel no tengo una manera directa de averiguar si hubo carry en realidad hubo acarreo si la suma en valor absoluto da menor que el valor anterior de la suma.

Pero eso en realidad no lo preciso hacer así y simplemente pregunto si hay carry, como si existiera una función que dijo hubo acarreo. Porque yo sé que cuando lo pase a assembler voy a poder consultar por las banderas. Entonces acá podemos preguntar if como si existiera una función que me dice que subo a carreo en la última suma y en ese caso retorno el índice actual si no le sumo 1 al índice y todo esto lo voy a hacer Mientras que i sea menor a 1024, que son las posiciones que tiene este vector.

Si salgo del loop y no ocurrió acarreo en ningún momento, entonces tengo que retornar 0. Bien. Entonces, ahora... Voy a pasar a compilar esto en Assembler de 8086. Tengan en cuenta que cada elemento de vector ocupa 2 bytes. Por lo tanto, cuando yo voy a buscar el contenido del primer índice, como yo había dibujado acá en el ejemplito, voy por ejemplo a la posición S dos puntos cien. Ese es el elemento vector 0, que ocupa 2 bytes. Cuando quiero ir a la posición 1, vector de 1, en realidad tengo que ir a S2.102.

O sea, me voy moviendo de 2 en 2 en la memoria para ir obteniendo el dato a sumar. Si bien en alto nivel, yo acá usé I1. recorrí un índice hasta 1024. Entonces, eso voy a tener dos maneras de implementarlo. O llevo la cuenta por separado de la posición de memoria que le corresponde a la posición iésima de vector, que va a ir de dos en dos. O... Y por otro lado llevo ahí... O... Como sé que uno es el doble del otro, voy trabajando con el que más me conviene, que en este caso es ir de 2 en 2. Y cuando comparo con i, en vez de comparar con 1024, comparo con el doble de 1024, que es 2048.

Y cuando retorno a i, tengo que retornar la mitad de i. Y divido 2. Que eso es lo que vamos a hacer. Así que voy a empezar a escribir mi rutina, que se llama ejercicio 5 PROC. Tengo dos variables, una que se llama suma y una que se llama i. Como tengo suficientes registros disponibles, los asigno estas variables a registros. Por ejemplo, digo que ax va a ser suma y si puede ser el índice, por ejemplo. Así que... Pongo 0 en AX, lo sobreo con el mismo y eso da 0.

Así que esto básicamente es, estoy diciendo que en AX voy a llevar la suma.

## 00:10:01 – 00:15:01

Que arranca en 0. Pongo en 0 SI. Y acá como comentario voy a decir que SI es I. Y ahora empiezo a implementar este bucle. Para eso, yo sé que en algún momento voy a saltar acá al principio del bucle. Así que genero una etiqueta que le llamo do, en este caso. Y arranco a compilar esta parte. Suma. más igual vector de Y. Entonces tengo que ver si eso lo puedo compilar directo en una instrucción de assembler o si lo tengo que partir en partes.

Yo sé que NSBX arranca la base del vector, o sea la posición cero del vector. Y tengan bien presente, en la cartilla está, cuáles son la combinación de registros que puedo usar para poder acceder a memoria si ustedes se acuerdan, esto lo voy a poner por acá del teórico para direccionar memoria podemos usar BX o BP más SI o DI más un inmediato. Y cualquiera de ellos es opcional.

Tiene que haber por lo menos uno, pero cualquiera de ellos es opcional. Entonces, en este caso, nosotros lo que tenemos, BXVP más el inmediato. En este caso, lo que nos dice la letra es es que Sbx está apuntando a la base del vector, o sea, al primer elemento del vector. Si yo quiero, entonces, calcular vector de Y, lo que tengo que hacer es S dos puntos BX más el desplazamiento. Que estoy usando ese Y. Que arranca en cero, pero que lo voy a tener que ir moviendo de dos en dos. Así que para hacer la suma, sí lo puedo compilar en una única instrucción, que sería ADD AX coma S dos puntos BX más SI.

Entonces S dos puntos BX es la base y le sumo el desplazamiento que arranca en cero y con eso toda esa palabra se la sumo a lo que tenía AX. Y esto es lo mismo que hacer suma suma más igual vector de Y. Ahora tengo esta consulta, si hubo acarreo, y esto es lo que yo les decía, que esto en alto nivel, acá lo puse como una función barrita carry, y en bajo nivel lo que tengo que hacer es comparar, esto ya me actualizó la flags, y tengo que ver si hubo acarreo. Así que... JamCarry, si ustedes miran hay una de las instrucciones, buscan la cartilla, una que llama JC, JamCarry, que si carry flag es 1, ahí toma el salto. Y en este caso es porque tengo que retornar y ahí voy a una etiqueta que voy a inventar que se llama fin, donde voy a calcular el valor de retorno en aX.

Si no hubo carry, lo que tengo que hacer es sumarle 1 a i. Pero yo en realidad estoy trabajando con los desplazamientos, no con los índices. Entonces, lo que hago es sumarle 2 a ese i. Y para evaluar while i menor a 1024, eso en realidad lo voy a comparar

## 00:15:05 – 00:19:55

con 2048. ¿Por qué 2048? Porque en vez de irme moviendo de uno en uno, me voy moviendo de dos en dos, porque estoy trabajando con palabras de 16 bits. En vez de comparar con 1094 comparo con 2048. Y ahora tengo que saltar, si es menor, JB a la etiqueta do. así que este bucle se va a repetir sumando las posiciones yésima de vector si hay acarreo va a saltar la etiqueta fin que la voy a escribir ahora si no hay acarreo suma 2 compara con 2048 y si no llegó a 1 vuelve otra vez acá y suma el siguiente elemento.

En la etiqueta fin lo que puedo hacer ahora es correr antes de la etiqueta fin Voy a poner en cero SI. Y ahora vamos a ver por qué. Porque tengo que retornar el resultado en AX. La letra decía que el resultado tenía que ser retornado en AX. Y que si no encontraba, no había carreo, retorno cero y si no retorno la posición y décima. Entonces ahora lo que hago es pongo en cero SI si terminó el bucle.

Y corro un lugar a la derecha, ese Y, que es lo mismo que dividirlo entre 2. Como me fui moviendo de 2 en 2, lo divido entre 2. Y lo paso a X, que es donde tiene que estar el resultado. Y ahí terminó. mi programa ejercicio 5 en P. Entonces, repasamos un poquito para ver que fuimos haciendo una compilación bastante fiel. Suma, lo puse en AX que arranca en 0 y voy a usar SI pero con la distinción de que me voy a ir moviendo de 2 en 2 porque los elementos del vector ocupan 2 bytes cada uno que también arranca en 0.

Tengo la etiqueta do, que me indica dónde arranca el bucle. Sumo la palabra apuntada por S, BX más SI. SI arranca en cero. S, dos puntos BX, arranca al primer elemento del vector. Y lo voy acumulando en AX. Si hay acarreo, voy a la etiqueta fin. Por ahora supongamos que no hay acarreo. le sumo 2 a ese i, entonces básicamente estoy parándome en el segundo elemento de vector, o sea, vector de 1. Comparo ese i con 2048 en vez de compararlo con 1024, porque me fui moviendo de 2 en 2 en vez de 1 en 1.

Si es menor, voy a la etiqueta do y esto se empieza a repetir hasta 1024 veces se corre este loop. Si nunca hubo acarreo, en esos 1024 elementos, entonces, en algún momento, cuando da 2048, este salto no se toma, se pone SI en 0, se corre a la derecha en lugar de SI, sigue valiendo 0, se carga AX con SI, o sea que AX vale 0, y retorno, y por lo tanto AX quedó en 0, que era lo que quería. Si en algún momento hubo acarreo, O sea, haciendo esto mismo, la posición 0 no hubo acarreo, la 1 no hubo acarreo. Supónganse que estoy en la 10, la posición 10, en ese caso SI vale 20, porque fui de 2 en 2.

Si hubo acarreo, salta fin, lo divido entre 2, lo corrompo a la derecha y lo divido entre 2, o sea que 20 dividido por 2 me da 10. Pongo a x con lo que tiene ese y que es 10 y retorno y de vuelta es equivalente a retornar y. Así que con eso termina este ejercicio.
