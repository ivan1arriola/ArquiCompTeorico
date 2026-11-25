---
id: "2023_lab_01_presentacion"
curso: "Arquitectura de Computadoras"
categoria: "fuera_de_temario"
tema_codigo: "FUERA"
tema: "Laboratorio de Arquitectura de Computadoras"
tipo: "laboratorio_2023"
anio: 2023
numero: 1
titulo: "Laboratorio 2023 — Presentación"
duracion: "00:14:14"
fragmentos: 3
subtitulos: 244
palabras: 2030
fuente_vtt: "OpenFING/Laboratorio_2023/vtt_originales/2023_lab_01_presentacion.vtt"
archivo_jsonl: "OpenFING/Laboratorio_2023/2023_lab_01_presentacion_fragmentos.jsonl"
---

# Laboratorio 2023 — Presentación (2023)

- **Tema:** FUERA — Laboratorio de Arquitectura de Computadoras
- **Tipo:** Presentación de Laboratorio (2023) | **Año:** 2023 | **Duración:** `00:14:14` | **Fragmentos:** 3 | **Palabras:** 2030
- **VTT original:** `OpenFING/Laboratorio_2023/vtt_originales/2023_lab_01_presentacion.vtt` | **JSONL RAG:** `OpenFING/Laboratorio_2023/2023_lab_01_presentacion_fragmentos.jsonl`

> **Nota para agentes de IA:** Transcripción automática depurada en párrafos sin invención ni corrección académica del texto hablado. Contrastar términos técnicos contra `02_Apuntes_Teoricos/` y citar `id` + marca temporal.

## Índice de bloques (5 min)

| Bloque | Rango | Palabras | Inicio texto |
|---:|---|---:|---|
| `p001` | `00:00:01 – 00:05:05` | 778 | Bueno, muy bien. La idea entonces ahora es presentarles el laboratorio de e... |
| `p002` | `00:05:05 – 00:10:05` | 686 | acuerdo a lo que ustedes hagan, o hacer, como vieron hoy en la clase, in y ... |
| `p003` | `00:10:06 – 00:14:14` | 566 | Puse out a X en vez de out. Ahí. Quedó sin espacio. Ahí. Ah. Esto se llama ... |

---
## 00:00:01 – 00:05:05

Bueno, muy bien. La idea entonces ahora es presentarles el laboratorio de este año. Voy a hacer una mini presentación del programa con el que lo van a tener que trabajar. que es de 886, digamos. Hoy no tenemos mucho tiempo, así que apenas les voy a mostrar. Es doble clic, lo levantan, como vieron ahí. Es un JAR, o sea, está hecho en Java, el Arquisim. Es un simulador de 886 que particularmente cubre todo el subconjunto de instrucciones que vemos en el curso.

Porque, de hecho, fue por un proyecto de grado, digamos, de esta facultad. Y la idea es justamente que permite... simular una PC, digamos, con una CPU 886, particularmente la CPU, lo que estamos simulando, y poder interactuar con ella y poder ir ejecutando paso a paso el programa, poder hacer entrada-salida, poder inspeccionar partes de la memoria y ese tipo de cosas que si no sería un poquito más complicado hoy en día, tendrían que Trabajar con una máquina virtual o algo. Hoy en día ustedes saben que ustedes no tienen acceso directo a los recursos de la computadora. El sistema operativo está atrás y no les va a permitir hacer entrada-salida, por ejemplo, así nomás.

O inspeccionar cualquier parte de la memoria, etc. Y además que conseguir una máquina hoy en día que sea compatible con 8086 es un poquito más difícil. Las PCs en general vieron que sí son compatibles, las que son Intel, pero... Ya que estamos en la era de los 64 bits, cuando ocurre en un sistema operativo de 64 bits, ahí el CPU no permite ejecutar código de 16 bits. Sí permite cuando está en modo de 32 bits. Así que son temas técnicos por los cuales es más sencillo trabajar con un simulador como es el ArchiSim. Así que, bueno, básicamente las ventajas son estas que están acá. Van a poder testear fácilmente, van a poder debuggear. Si programan a bajo nivel, tienen también a disposición de ustedes depuradores. Si ustedes hacen un programa, mismo lo compilan en C y después lo pueden depurar en Assembler, en código máquina, con GDB o con Visual Studio, si trabajan en Windows, yo qué sé.

Pero, de vuelta, está atrás el sistema operativo, etc. Y nosotros en este curso estamos todavía un poquito alejados de esa parte y estamos trabajando derecho con la máquina, por lo cual es más conveniente trabajar con un simulador de este estilo. No, desventajas, ninguna desventaja. Son todas desventajas, una cosa de locos. Básicamente, ustedes van a poder escribir un programita en Ascender directamente, darle un botón de compilar, les va a dar errores si hay algún lugar donde hay alguna instrucción que no entendió, lo que sea. Y eventualmente, si está todo bien, van a pasar a hacer la vista del ensamblado, digamos. que teóricamente debería mostrarles el código máquina de cada instrucción. Esa parte no está implementada.

Eso sí, sería una de las desventajas. No pueden ver realmente el código máquina de cada instrucción porque no implementamos esa parte, pero sí van a poder ir ejecutando paso a paso, etcétera. Van a poder ir monitoreando memoria, registros, etcétera. Pueden ir ejecutando y si ven que hay algo que en algún lugar se desvió de lo que a ustedes les parecía, O pueden poner lo que se llama un breakpoint, que es un punto donde usted dice, bueno, corre el programa y parate en este lugar. Y de ahí, si quieren, pueden ir hacia atrás. Como ir hacia atrás en el tiempo y des-ejecutar instrucciones y después volver a ejecutarlas para ver qué fue lo que pasó, ese tipo de cosas. Así que, básicamente, para la demo necesitan cualquier computadora que soporte Java.

No va a andar en un celular con Android, pero computadora, computadora sí va a andar en todas. Lo levantan dándole doble clic. Si tienen bien instalado Java en su computadora, con doble clic, un jar se levanta automáticamente. Lo descargan del sitio Eva. Y si no, java-jar y el nombre de jar. Y eso también levanta si están en una línea de comandos. Entonces rápidamente les voy a mostrar un ejemplito muy chiquitito de cómo sería la interfaz cuando levantan el ArchiSim.

Tienen algo así donde básicamente está la pantallita, están los registros que al principio está todo acá con valores por defecto. Por acá van a tener la salida de ensamblado, mensajes cuando mandan a ensamblar si hay algún error se los van a mostrar por acá. La parte de puertos, ahí es donde van a poder interactuar, ver las salidas que produzca el programa. El programa, mientras ejecuta, podrá escribir en algunos lugares de memoria, de

## 00:05:05 – 00:10:05

acuerdo a lo que ustedes hagan, o hacer, como vieron hoy en la clase, in y out, por ejemplo, para acceder a teóricos dispositivos que habrían por ahí, periféricos en particular. Ustedes van a decir, bueno, quiero mandar cierto dato a cierto puerto. Bueno, esa información va quedando toda registrada en esta ventanita de puertos. Ustedes pueden ver a lo largo de la ejecución del programa qué fue los datos que fueron mandando por cada uno de los puertos de entrada y salida. Entonces, bueno, supongamos que creamos un programita nuevo. Ya me da el esqueleto que tiene cualquier programa. Básicamente tiene cuatro secciones.

La sección de data es donde uno inicializa datos, estructuras de datos que ustedes quieran, que tengan ciertos valores. Por ejemplo, acá irían variables que no están en registros. Ustedes se acuerdan cuando tienen un programa y tienen algunas variables y tienen, por ejemplo, algunas variables globales. Esas puede ser que vayan a lo que se llama el heap o en una parte de memoria donde están esas variables ahí almacenadas y cada vez que yo vaya a accederlas, simplemente las referencio En tal posición de memoria está el dato, lo puedo leer o escribir. Eso va en el segmento de datos. O pueden ahí, por ejemplo, poner constantes de texto, por ejemplo.

El segmento de código es donde ustedes van a poner todas sus rutinas. La rutina principal, donde está la inicialización, etc. Y luego pueden crear sus rutinas y llamarlas. una sección de puertos donde ustedes describen a efectos de la simulación qué pasa cuando ustedes hacen IN a un puerto. Hay dos tipos de puerto en este simulador, unos que son los que son definidos por tiempo, que quiere decir que desde este momento hasta 20 instrucciones más adelante, si yo leo este puerto, tengo tal dato. Luego, por otras 50 instrucciones, si leo ese puerto tengo otro dato y así sucesivamente. Y tenemos otros puertos que le llamamos puertos simples, donde simplemente decimos bueno, en este puerto cada vez que lea me va a ir devolviendo un dato de una secuencia que yo puedo definir.

Entonces en este ejemplito que acá está comentado dice si yo leo el puerto 200, la primera vez que lo lea me va a devolver 1, la segunda vez 2, la tercera vez 3 y así sucesivamente. Y luego hay una sección de interrupciones que es donde se facilitaría definir rutinas de atención a interrupciones, pero que para este año en el laboratorio no tiene interrupciones, así que no van a usar esta sección, no la van a precisar. Pero normalmente uno ahí pondría rutinas que atienden interrupciones. Entonces, bueno, por ejemplo, acá en dato yo puedo decir, bueno, tengo mi variable, mi var y que es una palabra que vale 0x1234 por ejemplo. Y luego en el código puedo agarrar y decir bueno voy a hacer mov ¿se acuerdan?

para cargar en un registro. Por ejemplo en el registro ax le voy a poner pp. que es más fácil de ver. Acá no se ve mucho. Pepe. Entonces, yo en este ejemplito, ahora voy a cargar, entonces, esta entrada y salida, no, y aparte que desde acá no se ve nada. Ahí dice Pepe, ¿no? ¿Estoy bien ahí por lo menos? Ah, porque cada vez que aprieto una tecla aparecen varias. Bien, mov ax, pp, entre paréntesis rectos, le estoy diciendo, bueno, cargá el contenido de la variable que está en la etiqueta pp en ax.

Y después le voy a decir que lo mande out ax, al puerto, no sé, 123, por ejemplo. Sí, le voy a... Bueno, 1223 dice, no. Espérame, güey. Ahí está. Ahí está. Entonces ahora le digo compilar. Ah, perdón, tengo que grabar porque no estoy en ningún fuente. Y a este le vamos a llamar. ¿Dice algo? Listo.

Nuevo. Perfecto. Le decimos, bueno, vamos a compilar. Y ahí me da los errores que haya escrito mal. Por ejemplo... Ahí me dice error semántico en la línea 7. Tiene que ser un inmediato de 8 bits a X o a L. Ah, porque le puse al revés.

## 00:10:06 – 00:14:14

Puse out a X en vez de out. Ahí. Quedó sin espacio. Ahí. Ah. Esto se llama Pair Programming. Bueno, entonces vieron que ahí compiló, por ejemplo, y ahí vemos las instrucciones. Y ya vemos que cuando lo mando a ejecutar, por ejemplo, yo le voy a decir, bueno, dale un paso. Cargó en AX el contenido que había en la variable.

La variable le tocó la posición 0 respecto a DS, que se ve que está acá. ¿Sí? y cargo 1, 2, 3, 4. Y ahí vemos el valor. Cuando yo le mando a hacer un out, ahí manda el valor. Lo escribe en decimal. Está en decimal el valor. Por eso que 0x1234 es ese número que está ahí. Si yo digo, ah, bueno, quiero ver bien cómo fue esto, puedo ir para atrás y ejecutar hacia atrás, deshacer los cambios, volver a ejecutar y ver qué fue lo que fue pasando, por ejemplo. Bueno, la idea de esto igual es que ustedes jueguen un poco, que prueben haciendo primero algún programita chiquito y después sí se tiren a hacer el laboratorio.

Un detallecito, voy a ver si lo puedo poner, para mostrar como un ejemplito nomás, es que yo acá, hola, proc, yo puedo hacer procedimientos. Entonces acá puedo hacer, bueno, push a X, por ejemplo. Bueno, debe haber unas cuantas P de más, ¿no? Una Y a Y. Ahí, red. Red dice, ¿no? Sí. Hay dos R. Ah, bueno, este teclado está tremendo. Bueno, y acá le digo hola, end P. Terrible. ¿Dice end P ahí?

Ahora sí. Bien. Entonces acá vengo y digo call hola. No, es malo, este teclado es malo. Bueno, ahí está. Hola, dice el otro, ¿no? Ahí está. Mirá, acá mando a compilarme y me va a decir, mirá, en la línea 5 pusiste cualquier cosa. No, en la línea 9, porque puse call. Así que en eso traten de agarrar un teclado que ande bien.

Y miren, les voy a mostrar otra cosa acá. Si yo acá pusiera DB5 Ahí compilé. Vean ahora que quedó corrido respecto a lo que habíamos visto hoy, que yo decía que estaba en la dirección cero. Ahora vieron que apunta a DS 2.1. Eso es porque yo agregué un byte en la sección de datos antes de la variable. Antes de Pepe agregué un byte con un valor por ahí. Entonces eso lo van viendo ahí. Si tuviera más variables iría cambiando, se va calculando. Y bueno, ustedes ahí pueden ejecutar.

Salta el call, salta la bifurcación. Pueden ir viendo en el stack qué es lo que fue pasando. Acá quedó la dirección de retorno. Se ejecuta, se hace un push. Bueno, perdón, ahí hice un red. Esto está mal programado porque yo ahora cuando haga red va a explotar todo, ¿verdad? Tenía que haber hecho un pop por un momento. Sí, porque está en la rutina red, va a tratar de volver y ahí va a explotar todo. Eso porque acá el ejemplito hacía un push y no hacía nada más. O sea, había que haber hecho algo. Suponía que acá uno hacía algo, algo, y luego hacía pop a X.

Bueno, bien, la idea es que jueguen un poquito con un teclado que ande bien, pero se tienen que acostumbrar porque la tarea va a tener que funcionar en este simulador. Nosotros vamos a testearlo con este simulador.
