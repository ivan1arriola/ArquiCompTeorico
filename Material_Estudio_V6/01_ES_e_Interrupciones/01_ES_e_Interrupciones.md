---
title: "Entrada/salida e interrupciones"
subtitle: "Cómo resolver el problema de E/S del examen: de la letra al C y del C al 8086"
numero: "01"
ficha: "Material de estudio personalizado V6 (no oficial) · Notas de Teórico 15 y 16 · Revisión: 06/12/2026 · Examen: 15/12/2026"
lang: es
---

# Para qué sirve este documento

En los seis exámenes más recientes (dic. 2024 a jul. 2026) **5 de los 12 problemas** fueron de E/S con interrupciones: un dispositivo que avisa por interrupción, un timer, puertos de solo lectura o solo escritura, y la consigna de programar todas las rutinas en C y, a veces, compilarlas a 8086. Para aprobar el examen hay que tener bien **un problema entero y dos preguntas**, así que este tipo de problema es el candidato natural a "problema seguro".

| Examen | Problema | Qué se pide | Máquina |
|---|---|---|---|
| 13/02/2025 | 2 (letrero de LEDs) | C | no se indica |
| 23/07/2025 | 2 (balanza) | C | no dedicada |
| 15/12/2025 | 2 (velocidad crucero) | C | dedicada |
| 11/02/2026 | 1 (receptor de mensajes) | C y 8086 | no dedicada |
| 23/07/2026 | 1 (máquina expendedora) | C | no se indica |

: Problemas de E/S e interrupciones en los exámenes recientes (letras en `Pruebas_anteriores/.../20AA/solExAC*.pdf`).

El índice por temas del curso registra además E/S e interrupciones en 13 exámenes entre febrero de 2020 y febrero de 2024, más los parciales 2018, 2020, 2/2022 y 2/2024.

Este documento tiene cuatro partes: la **teoría justa** de las Notas 15 y 16, los **detalles del 8086** que se usan al compilar, un **método paso a paso** y **tres problemas de examen resueltos y verificados**. Al final hay una lista de problemas para practicar y un resumen de una página.

::: clave
**La idea en una frase.** Un problema de E/S se resuelve como una **máquina de estados**: las variables globales guardan el estado, cada rutina de interrupción es un evento que lo cambia, y las salidas se escriben con `out` en los puertos.
:::

# Teoría justa

## Buses y acceso a la E/S

La CPU, la memoria y la E/S se conectan por un **bus**, formado por tres grupos de líneas: **direcciones** (qué posición de memoria o qué dispositivo), **datos** (lo que se transfiere) y **control** (señales como `Memory_Read`, `I/O_Write`, `Interrupt_Request`, `Interrupt_ACK`, `Bus_Request`, `Bus_Grant`, `Clock` y `Reset`). [N15, §15.2]

La CPU se comunica con cada **controlador de E/S** a través de unos pocos **registros** del controlador. Hay dos arquitecturas para llegar a ellos [N15, §15.5.2]:

| | E/S aislada (separada) | E/S mapeada en memoria |
|---|---|---|
| Espacio de direcciones | propio, distinto del de memoria | el mismo que la memoria |
| Instrucciones | especiales: `IN` y `OUT` | cualquier instrucción que accede a memoria |
| Ejemplo | familia Intel (8086) | SPARC y la mayoría de los RISC |
| Ventajas | todo el mapa queda para memoria; instrucciones de E/S cortas; fácil ver en el código qué es E/S | no hacen falta instrucciones ni pines especiales; set de instrucciones más chico |

: Las dos formas de acceder a los controladores. Ventajas según las Notas 8086, parte 3 (2017).

Un registro de E/S **no se comporta como memoria** aunque se acceda como tal [N15, §15.5.2]:

- **solo lectura:** escribirlo no tiene efecto;
- **solo escritura:** leerlo da un valor impredecible;
- **lectura/escritura independiente:** en la misma dirección hay dos registros distintos, uno que se lee y otro que se escribe;
- **lectura/escritura normal:** se comporta como una posición de memoria.

Los registros típicos de un controlador son **datos de entrada**, **datos de salida**, **estado** (por ejemplo "hay un dato disponible" o "hay un pedido de interrupción pendiente") y **control** (órdenes al controlador). Como algunos bits pueden no estar definidos, **se compara usando máscaras**: `(in(ESTADO) & 0x80) != 0` y no `in(ESTADO) == 0x80`. [N15, §15.5.2]

::: ojo
**En las letras de examen, la descripción de cada puerto es parte de la consigna.** "Solo escritura" significa que no se puede leer para saber qué se escribió antes: si hace falta, se guarda una copia en una variable. "El contenido se elimina una vez leído" significa que hay que leerlo **una sola vez** por evento y guardarlo en una variable local.
:::

## Polling o interrupciones

Con **polling** (en el curso, "poleo") el programa consulta en un bucle el registro de estado del controlador hasta que hay algo para hacer. Las Notas lo ilustran con una terminal: a 5 teclas por segundo y una CPU de 1 MIPS, de las 200.000 instrucciones disponibles entre tecla y tecla solo se usan unas 1000 para procesarla; el resto se pierde en el bucle de espera. [N16, §16.2.1]

La solución es que el controlador **avise** cuando necesita a la CPU: eso es una interrupción.

> Una interrupción consiste en un mecanismo que provoca la alteración del orden lógico de ejecución de instrucciones como respuesta a un evento externo, generado por el hardware de entrada/salida en forma asincrónica al programa que está siendo ejecutado y fuera de su control. [N16, §16.3]

Las tres palabras importantes son **alteración** (la próxima instrucción no es la apuntada por IP sino la primera de la rutina de servicio), **externo** (lo genera el hardware de E/S) y **asincrónico** (el programa no controla cuándo pasa).

## Pedido de interrupción: nivel o flanco

El controlador tiene una salida (INT, INTR o IRQ) que vale 1 mientras tiene un pedido pendiente; suele ser el reflejo de un bit del registro de ESTADO. Baja a 0 cuando la rutina hace lo que el controlador considera "pedido satisfecho" (leer el dato, leer el estado, escribir un registro, según el dispositivo). La CPU consulta su entrada INT **al final de cada instrucción**. [N16, §16.4]

| Detección | La CPU ve un pedido cuando… | Consecuencia |
|---|---|---|
| por **nivel** | la entrada INT está en 1 | si al terminar la rutina INT sigue en 1, se vuelve a invocar enseguida |
| por **flanco** | INT pasó de 0 a 1 | un pedido que llega mientras INT ya está en 1 no genera flanco y se pierde |

: Nivel y flanco [N16, §§16.4.1–16.4.2].

El problema del flanco aparece cuando varios controladores comparten la línea en **OR cableado**: si B pide mientras A todavía tiene INT en 1, la CPU no ve ningún flanco nuevo; si la rutina atiende solo a A y termina, B queda sin atender y **todo el mecanismo se bloquea**. La estrategia correcta es asegurarse de que la entrada INT **estuvo en 0 en algún momento** antes de salir (por ejemplo, seguir recorriendo los controladores hasta que ninguno tenga pedido pendiente). [N16, §16.6.2]

## Qué hace la CPU al aceptar una interrupción

Según las Notas, la CPU [N16, §16.5]:

1. "termina" la instrucción actual (el pedido se mira después de la etapa de escritura y antes del siguiente *fetch*);
2. **salva el IP** para poder volver (en Intel, en el stack; en SPARC, en un registro); Intel salva además las **banderas** y el **CS**;
3. **identifica** qué controlador pidió;
4. obtiene la **dirección de la rutina** de servicio (en x86, del vector de interrupciones);
5. **enmascara** las interrupciones (no acepta nuevas hasta el retorno o hasta que la rutina las habilite);
6. salta a la primera instrucción de la rutina.

En el 8086, después de aceptar la interrupción n, el stack queda así (crece hacia direcciones bajas):

| Dirección | Contenido | Lo apiló |
|---|---|---|
| SP + 4 | FLAGS del programa interrumpido (con IF = 1) | `PUSHF` implícito |
| SP + 2 | CS del programa interrumpido | `PUSH CS` implícito |
| SP | IP de la instrucción siguiente | `PUSH IP` implícito |

: Stack al entrar a la rutina: 6 bytes. `IRET` los desapila en orden inverso [CART, fila INT].


## Identificar al controlador

| Mecanismo | Cómo funciona | Prioridad |
|---|---|---|
| Líneas INT independientes | una entrada INT por controlador (SPARC las tiene codificadas en 4 bits) | la que fije la CPU |
| INT/INTA en cadena (*daisy chain*) | una sola INT en OR cableado; la CPU responde con INTA, que se propaga de controlador en controlador; el primero con pedido pendiente corta la cadena y pone su identificador en el bus de datos | implícita: gana el más cercano a la CPU |
| Controlador de interrupciones (8259) | recibe varias IRQ, pide a la CPU por INT y, al recibir INTA, pone en el bus el identificador configurado para esa IRQ | configurable en el 8259 |
| Por software | todos en OR a una INT; la rutina recorre los registros de estado hasta encontrar el bit de pedido en 1 | la del recorrido: lineal (fija), con tabla (configurable) o *round-robin* (equitativa) |

: Formas de identificar quién interrumpió [N16, §16.6 y §16.8.1].

## Habilitar y deshabilitar

Las Notas distinguen dos mecanismos [N16, §16.7]:

- **Enmascaramiento (global):** un bit de la CPU (en x86 el bit **IF** de FLAGS) que, en 0, ignora todos los pedidos. Se cambia con `enable()`/`disable()` en C y con `STI`/`CLI` en 8086. **La CPU pone IF en 0 al entrar a la rutina**, la instrucción de retorno restaura el valor anterior, y **al encender, la CPU arranca con las interrupciones enmascaradas**.
- **Deshabilitación (selectiva):** un bit MASK_INT en el registro de CONTROL de cada controlador: `salida INT = bit INT de ESTADO AND bit MASK_INT de CONTROL`.
- La entrada **NMI** (*Non Maskable Interrupt*) no se puede enmascarar; se usa para eventos críticos como falla de alimentación o error de paridad de memoria.

Sobre **prioridades** [N16, §16.8]: con pedidos simultáneos decide el esquema de prioridad (fija, configurable o sin prioridad). Si la rutina habilitó las interrupciones, solo se acepta un pedido de nivel igual o superior al que se está atendiendo; Intel lleva ese nivel en el registro ISR del controlador de interrupciones.

## Contexto y máquina dedicada o no dedicada

La rutina de interrupción debe **preservar el contexto** del programa interrumpido: registros, banderas y variables. El 8086 salva solo FLAGS, CS e IP; el resto lo salva la rutina. [N16, §16.9.1]

| | Máquina **no dedicada** | Máquina **dedicada** |
|---|---|---|
| Qué corre | muchos programas, de equipos distintos | solo nuestro programa |
| Registros en la rutina | salvar todo lo que se toque (`PUSH`/`POP`) | se pueden acordar reglas para no salvar |
| `main` | instala, inicializa y **termina** (no puede quedar en un bucle infinito: ocuparía el 100 % de la CPU) | instala, inicializa y queda en `while (1)` |
| Dónde va la lógica | toda en las rutinas de interrupción | en el `main`, en las rutinas o repartida |
| Interrupciones al instalar | **hay que deshabilitarlas** (no sabemos en qué estado las dejó el sistema) | ya arrancan deshabilitadas; igual hay que habilitarlas al final |

: Máquina dedicada y no dedicada [N16, §§16.9.1–16.9.2; OF-P9, 00:45:26–01:00:29].

::: docente
**Práctico 2020, OpenFING.** El docente insiste en que, en una máquina no dedicada, "antes de este código se ejecutó otra cosa", por ejemplo el sistema operativo, y por eso no sabemos si las interrupciones están habilitadas: hay que llamar a `disable()` antes de instalar. En una máquina dedicada la CPU arranca con las interrupciones deshabilitadas, así que el `disable()` no es imprescindible, pero el `enable()` sí. También remarca que, si la máquina no es dedicada, la lógica tiene que estar sí o sí en las interrupciones. [OF-P9, 00:45:26–00:50:25 y 00:55:29–01:00:29]
:::

**Polling dentro de un sistema con interrupciones.** Si un dispositivo no interrumpe, se lo consulta en la rutina de un **timer** (reacciona con un retraso de hasta un período) o en el `main` (reacciona enseguida, pero solo vale en máquina dedicada). [N16, §16.9.2]

# El 8086 en los problemas de E/S

## Vector de interrupciones

El vector de interrupciones ocupa las direcciones absolutas **0 a 1023** (00000h–003FFh): **256 entradas de 4 bytes**. La entrada n está en la dirección **4·n**: primero el **desplazamiento** (2 bytes, se carga en IP) y después el **segmento** (2 bytes, se carga en CS). [N8086-3; OF-P10, 00:45:19–00:50:23]

| n | Dirección del desplazamiento | Dirección del segmento |
|---:|---:|---:|
| 8 | 4·8 = 32 | 34 |
| 9 | 36 | 38 |
| 40 | 4·40 = 160 | 162 |
| n | 4·n | 4·n + 2 |

: Cálculo de la entrada del vector. Los números 8 y 40 son los del examen de febrero de 2026.

## Instrucciones que se usan

| Instrucción | Qué hace (cartilla del curso) |
|---|---|
| `INT n` | `PUSHF`, `PUSH CS`, `PUSH IP`; `CS:IP = Mem[n·4]`; pone **I = 0** y **T = 0** |
| `IRET` | `POP IP`, `POP CS`, `POPF` (restaura todas las banderas, incluida IF) |
| `CLI` / `STI` | IF = 0 / IF = 1 (`disable()` / `enable()`) |
| `IN AL, DX` · `IN AX, DX` | lee un byte o una palabra del puerto cuya dirección está en DX |
| `OUT DX, AL` · `OUT DX, AX` | escribe un byte o una palabra en el puerto DX |
| `PUSHF` / `POPF` | apila y desapila FLAGS |

: Instrucciones de interrupciones y E/S del 8086 [CART; N8086-3]. Una interrupción de hardware hace lo mismo que `INT n`, con el n que pone el 8259 en el bus.

Con `IN` y `OUT` la dirección del puerto se pone en **DX** (también existe la forma con dirección inmediata de 8 bits, `IN AL, 2Ch`). En los problemas los puertos tienen nombres simbólicos, así que conviene usar siempre DX.

## Variables con `CS:`

::: docente
**Por qué las rutinas usan `CS:[variable]`.** Cuando empieza la rutina de interrupción, lo único que se sabe con certeza es el valor de **CS**, porque lo cargó el vector. DS puede haberlo cambiado el programa interrumpido. Si se acuerda que DS y CS apuntan a la misma región cuando se cargó el programa, se accede a las variables prefijando CS (por ejemplo `INC WORD PTR CS:[tics]`) y eso funciona aunque alguien haya modificado DS. [OF-P10, 00:35:18–00:40:17; P10, pregunta e]
:::

## Instalar una rutina

```asm
        CLI                                   ; disable(): nadie interrumpe a mitad de la instalación
        XOR  AX, AX                           ; AX = 0
        MOV  ES, AX                           ; ES apunta al segmento 0, donde está el vector
        MOV  WORD PTR ES:[4*N], OFFSET rutina  ; desplazamiento de la rutina en la entrada N
        MOV  WORD PTR ES:[4*N+2], SEGMENT rutina ; segmento de la rutina
        STI                                   ; enable()
```

Esta es la forma de las soluciones oficiales y de la presentación del Práctico 10 [E2602; PP10]. `OFFSET` y `SEGMENT` son los operadores del ensamblador del curso. Si la letra da la dirección física de la rutina (Práctico 10, ej. 1 B), hay que partirla en segmento y desplazamiento: por ejemplo, la dirección 0x41024 puede escribirse como segmento 0x4102 y desplazamiento 0x0004.

::: ojo
**Errores frecuentes al compilar rutinas de interrupción**

- Terminar con `RET` en lugar de `IRET`.
- Usar registros sin salvarlos en máquina no dedicada (también AX y DX "solo para un `OUT`").
- Acceder a variables con DS en lugar de CS.
- Escribir la entrada del vector en `ES:[n]` en lugar de `ES:[4·n]`, o invertir el desplazamiento y el segmento.
- Instalar con las interrupciones habilitadas.
- En `IN`/`OUT`, olvidar que la dirección va en DX y el dato en AL (byte) o AX (palabra).
:::

# Método paso a paso

::: metodo
**De la letra a la solución en C**

1. **Inventario de E/S.** Hacer una tabla con cada puerto: nombre, si es de lectura o escritura, tamaño, qué significa cada bit y si se borra al leerlo. Hacer otra tabla con cada interrupción: nombre de la rutina, cuándo ocurre y, si se va a compilar, su número.
2. **¿Dedicada o no?** Lo dice la letra. Si no lo dice, conviene poner toda la lógica en las rutinas, porque esa solución vale en los dos casos.
3. **Máquina de estados.** Dibujar los estados (por ejemplo LIBRE, COBRANDO, ENTREGA) y, para cada interrupción, qué hace en cada estado. Los eventos que la letra manda ignorar también son transiciones: se quedan en el mismo estado.
4. **Tiempo.** Cada plazo se cuenta en *ticks* del timer: ticks = plazo × frecuencia. Por ejemplo, 20 ms a 1 kHz son 20 ticks; 5 min a 1 Hz son 300 ticks; 250 ms a 400 kHz son 100.000 ticks, que no entran en 16 bits. El contador se **reinicia** en el evento desde el que se mide el plazo.
5. **Variables globales.** Una variable `estado`, los contadores y los *buffers*, con el tipo más chico que alcance. Si un contador crece sin límite, hay que saturarlo para que no dé la vuelta (desborde).
6. **`main`.** `disable()`, instalar las rutinas, inicializar las salidas (apagar displays y motores), `enable()`. Si la máquina es dedicada, terminar en `while (1)`; si no, retornar.
7. **Rutinas.** Leer cada puerto una sola vez en una variable local; usar máscaras para los bits; hacer el `switch` sobre el estado; escribir las salidas con `out`.
8. **Repasar contra la letra.** Revisar cada frase de la letra y marcar dónde quedó resuelta. Revisar especialmente los casos borde: llega un evento en un estado inesperado, un contador llega justo al límite, un valor es 0.
:::

::: metodo
**Del C al 8086**

1. Definir los datos con `db` (byte) y `dw` (palabra), por ejemplo `mensaje db 16 dup(0)`.
2. Escribir `main` con el patrón de instalación (`CLI`, `ES = 0`, vector en `4·n`, `STI`).
3. Cada rutina: `PUSH` de los registros que usa (en el orden en que después se desapilan al revés), cuerpo con variables `CS:[...]`, `POP` y `IRET`.
4. `in(P)` se traduce como `MOV DX, P` seguido de `IN AL, DX`. `out(P, v)` se traduce como `MOV DX, P`, `MOV AL, v` y `OUT DX, AL`.
5. `if`/`else` se traducen con `CMP` y saltos; para valores sin signo se usan `JA`/`JB` y para valores con signo `JG`/`JL`.
:::

# Problemas de examen resueltos

Primero van las tres consignas. Conviene intentarlas antes de leer las soluciones de la sección siguiente.

## Consignas

::: {.consigna etiqueta="Ejercicio 1 · Examen 11/02/2026, Problema 1"}
Se desea construir un receptor de mensajes sincronizados por tiempo. En este sistema, solo se aceptan mensajes donde cada byte se recibe en una cierta ventana de tiempo.

El mensaje se lee en el puerto de entrada/salida de solo lectura `MENSAJE_ENTRADA`. Cada vez que hay un nuevo byte disponible para ser leído, se dispara la interrupción `nuevoByte()`. El contenido del puerto es eliminado una vez leído.

Los mensajes están formados por tiras de 16 bytes. Una vez recibido el primero, cada byte debe llegar como máximo 20ms más tarde. Si se excede ese límite, el mensaje recibido hasta el momento debe ser descartado, incluyendo el byte que llegó tarde.

Una vez recibidos los 16 bytes del mensaje. Estos se deben escribir en los puertos entrada/salida de solo escritura de 1 byte que se encuentran en las direcciones desde `MENSAJE_SALIDA` hasta `MENSAJE_SALIDA + 15`.

Se dispone de un timer con frecuencia de 1KHz que interrumpe invocando la rutina `tiempo()`.

Se pide:

a) Implementar todas las rutinas necesarias para resolver el problema, sabiendo que la máquina no está dedicada a la tarea.

b) Compilar a 8086 todas las rutinas de la parte anterior, sabiendo que la interrupción del timer es la número 8 y la interrupción nuevoByte es la número 40.

[Letra textual: `solExAC202602.pdf`, págs. 1–2.]{.origen}
:::

::: {.consigna etiqueta="Ejercicio 2 · Examen 23/07/2026, Problema 1"}
Se propone la programación de una máquina expendedora (SnackArk) […]. El usuario elige el producto que desea comprar y presiona el botón confirmar. Al confirmar aparece en el display el monto total a pagar. A partir de este momento, el sistema acepta monedas como pago. La máquina mantiene actualizado en el display el monto restante para completar el pago. Durante el proceso de pago, el usuario puede presionar el botón cancelar. Al cancelar la máquina devuelve todas las monedas ingresadas y vuelve al estado inicial. Asimismo, si se ingresan monedas cuando no se está en etapa de pago, deben devolverse inmediatamente.

Cuando el monto ingresado alcanza o supera el precio del producto, la máquina acepta la compra. La máquina no entrega cambio. Luego de aceptar la compra, las monedas son transferidas a la caja permanente de la máquina. Se utiliza un mecanismo de entrega que debe hacer girar durante 5 segundos un cilindro asociado al producto seleccionado. Si la máquina permanece en proceso de pago durante más de 5 minutos sin recibir monedas, la compra se cancela automáticamente y las monedas ingresadas pasan a la caja de la máquina.

Aspectos de interacción con entrada/salida:

- Cuando se presiona el botón confirmar se genera una interrupción atendida por el manejador `confirmar()`. De igual forma para el botón cancelar se genera la interrupción `cancelar()`.
- Cada vez que se introduce una moneda se genera una interrupción `moneda()` y en el puerto de solo lectura `VALOR_MONEDA` de 8 bits se indica el valor de la moneda ingresada en binario. El costo de todos los productos (salen todos lo mismo) está dado por la constante `COSTO_PROD`.
- Se cuenta con un puerto de entrada/salida de solo lectura `PRODUCTO` de 8 bits utilizado para indicar el número del producto seleccionado por el usuario. Los productos están numerados del 1 al 255, no hay producto cero. El número de producto es válido inmediatamente después de que se recibe la interrupción `confirmar()` y se borra luego de leído.
- El puerto de entrada/salida de solo escritura `CTRL_CILINDRO` de 8 bits contiene el número del cilindro que debe accionarse. El valor 0 detiene todos los cilindros, en otros caso indica el número del cilindro a girar para dispensar el producto solicitado.
- El bit 0 del puerto de entrada/salida de solo escritura `CTRL_MONEDA` de 8 bits controla el mecanismo de monedas (0 guarda, 1 devuelve las monedas). Los bits 7..1 están reservados.
- Se cuenta con un puerto de entrada/salida de solo escritura `DISPLAY` de 8 bits, en el cual se coloca el monto restante expresado en binario.

Nota: el reloj del sistema tiene una frecuencia de 1Hz e invoca el manejador `reloj()`.

[Letra: `solExAC202607.pdf`, pág. 2; se omite la primera frase de contexto. La letra extraída no tiene un apartado "Se pide"; la solución oficial implementa las rutinas en C.]{.origen}
:::

::: {.consigna etiqueta="Ejercicio 3 · Examen 23/07/2025, Problema 2"}
La empresa El Chinchulín Alegre adquirió una nueva balanza de altas prestaciones para pesar sus productos. Se desea construir un controlador de display para desplegar el peso leído.

La balanza envía constantemente la información de su estado al controlador. Cada vez que un byte está disponible para ser leído en el puerto de E/S de solo lectura en la dirección `BALANZA` se invoca la interrupción `datoBalanza()`.

El formato del mensaje enviado por la balanza es: `STX | byte Estado | 5 bytes Peso Medido | 5 bytes Peso Tara | ETX`. El mensaje comienza con el carácter STX (código 0x02) y finaliza con el ETX (código 0x03). Contiene 1 byte de estado, 5 bytes para indicar el peso medido y otros 5 bytes para el peso de la tara.

Los 5 dígitos del peso y del peso de la tara están codificados en ASCII. Es válido considerar que el peso de la tara siempre será menor que el peso medido. El dígito más significativo es el último en ser recibido.

Byte Estado: e0 no se usa; e1: 0 = signo positivo, 1 = negativo; e2: 1 = fuera de rango; e3: 1 = movimiento; e4–e7 = 0. Se considera una lectura errónea si se produjo un movimiento al pesar, o si el peso está fuera de rango o si se indica peso negativo (situaciones indicadas por los bits e1, e2 y e3).

La pantalla se actualiza siempre con el peso neto cada vez que se produce una lectura sin error. El peso neto se calcula restando el peso de la tara del peso medido.

La pantalla está compuesta por 5 displays de 7 segmentos. Para actualizarlos se utilizan los bytes de E/S de solo escritura en las direcciones `PESO_NETO + n`, con n = [0..4], el dígito más significativo se escribe en la dirección `PESO_NETO + 4`. El bit más significativo de cada registro `PESO_NETO` enciende el display (un 1 enciende el display) y los siguientes 7 bits muestran el número en el display de 7 segmentos. Se debe encender únicamente los dígitos significativos. Ejemplo: si el peso neto resulta 00354, los primeros dos displays deben apagarse y encenderse los siguientes 3 con los números 354.

El display debe permanecer apagado mientras no se reciban datos válidos. Si el peso neto es 0 se debe mostrar un único 0.

Se dispone de la función `char digito7Segmentos(int digito)`, que convierte un dígito decimal a su correspondiente representación en 7 segmentos.

Se pide: escribir en lenguaje C, todas las rutinas necesarias para implementar el controlador del display sabiendo que la máquina NO está dedicada a la tarea. Se debe validar el formato del mensaje descartando el mensaje si no es correcto.

[Letra: `solExAC202507.pdf`, págs. 2–3; el formato del mensaje y la tabla del byte Estado se pasaron a texto.]{.origen}
:::

## Soluciones

Las tres soluciones en C se compilaron con gcc y se probaron contra secuencias de eventos simuladas (`Proyecto/Verificaciones/V6_01_ES_Interrupciones/verif_01.c`, todas las pruebas pasan). El código 8086 del ejercicio 1 se revisó instrucción por instrucción, pero **no se ejecutó en un simulador**.

### Ejercicio 1: receptor de mensajes (febrero 2026)

**Análisis.**

- **Inventario:** `MENSAJE_ENTRADA` es de lectura y se borra al leerlo; `MENSAJE_SALIDA … +15` son de escritura; las interrupciones son `nuevoByte` (40) y `tiempo` (8, a 1 kHz, o sea un tic por milisegundo).
- **Tipo de máquina:** no dedicada, así que toda la lógica va en las rutinas y `main` instala y retorna.
- **Estado:** cuántos bytes llegaron (`bytesRecibidos`) y cuántos milisegundos pasaron desde el último byte (`tics`). `tics` se **satura en 20** para que no desborde mientras no llegan bytes.

::: {.solucion etiqueta="Solución oficial (C), con dos erratas corregidas"}
```c
char mensaje[16];                      // buffer del mensaje en curso
char bytesRecibidos = 0;               // cuántos bytes válidos van
short tics = 0;                        // ms desde el último byte (saturado en 20)

void main() {
    disable();                         // máquina no dedicada: no sé cómo están
    // instalar tiempo() en la entrada 8 y nuevoByte() en la 40
    enable();
}                                      // retorna: la lógica está en las rutinas

void interrupt tiempo() {
    tics++;                            // un tic = 1 ms
    if (tics > 20)
        tics = 20;                     // saturar: evita el desborde
}

void interrupt nuevoByte() {
    char byte = IN(MENSAJE_ENTRADA);   // leer una sola vez: el puerto se borra
    if (bytesRecibidos > 0 && tics >= 20) {
        bytesRecibidos = 0;            // llegó tarde: descarto todo, incluido este byte
    } else {
        mensaje[bytesRecibidos] = byte;
        bytesRecibidos++;
        if (bytesRecibidos == 16) {    // mensaje completo
            bytesRecibidos = 0;
            for (short i = 0; i < 16; i++)
                OUT(MENSAJE_SALIDA + i, mensaje[i]);
        }
    }
    tics = 0;                          // el plazo se mide desde este byte
}
```
:::

Erratas de la solución publicada: `interupt` por `interrupt` en `nuevoByte`, y el comentario "instalar interrupciones" sin decir en qué entradas. La lógica es la de la oficial. La condición `bytesRecibidos > 0` hace que el **primer** byte de un mensaje se acepte aunque haya pasado mucho tiempo.

**Sobre el límite.** Con un timer de 1 kHz no se puede medir "exactamente" 20 ms: si `tics` vale 20, pasaron entre 20 y 21 ms desde el último byte. La oficial considera tarde un byte con `tics >= 20`. Es una decisión razonable que conviene **escribir como hipótesis** en el examen.

::: {.solucion etiqueta="Solución oficial (8086), con erratas corregidas"}
```asm
mensaje        db 16 dup(0)              ; char mensaje[16]
bytesRecibidos db 0                      ; char
tics           dw 0                      ; short

PROC main
     CLI                                 ; disable()
     XOR BX, BX
     MOV ES, BX                          ; ES = 0: segmento del vector
     MOV WORD PTR ES:[32], OFFSET tiempo     ; 4*8 = 32: desplazamiento
     MOV WORD PTR ES:[34], SEGMENT tiempo    ; 4*8+2: segmento
     MOV WORD PTR ES:[160], OFFSET nuevoByte ; 4*40 = 160
     MOV WORD PTR ES:[162], SEGMENT nuevoByte
     STI                                 ; enable()
     RET                                 ; no dedicada: termina
ENDP

PROC FAR tiempo
     INC WORD PTR CS:[tics]              ; no usa registros: nada que salvar
     CMP WORD PTR CS:[tics], 20
     JLE finTiempo
     MOV WORD PTR CS:[tics], 20          ; saturar en 20
finTiempo:
     IRET                                ; restaura FLAGS, CS e IP
ENDP

PROC FAR nuevoByte
     PUSH AX                             ; salvar todo lo que se toca
     PUSH DX
     PUSH BX
     MOV DX, MENSAJE_ENTRADA
     IN  AL, DX                          ; byte = IN(MENSAJE_ENTRADA)
     CMP BYTE PTR CS:[bytesRecibidos], 0
     JE  guardar                         ; primer byte: siempre se acepta
     CMP WORD PTR CS:[tics], 20
     JL  guardar                         ; a tiempo
     MOV BYTE PTR CS:[bytesRecibidos], 0 ; tarde: descartar
     JMP finNuevoByte
guardar:
     XOR BX, BX
     MOV BL, CS:[bytesRecibidos]         ; BX = índice
     MOV CS:[mensaje + BX], AL
     INC BYTE PTR CS:[bytesRecibidos]
     CMP BYTE PTR CS:[bytesRecibidos], 16
     JNE finNuevoByte
     MOV BYTE PTR CS:[bytesRecibidos], 0
     XOR BX, BX                          ; i = 0
     MOV DX, MENSAJE_SALIDA
copiar:
     CMP BX, 16
     JE  finNuevoByte
     MOV AL, CS:[mensaje + BX]
     OUT DX, AL                          ; OUT(MENSAJE_SALIDA + i, mensaje[i])
     INC DX
     INC BX
     JMP copiar
finNuevoByte:
     MOV WORD PTR CS:[tics], 0           ; tics = 0
     POP BX                              ; orden inverso a los PUSH
     POP DX
     POP AX
     IRET
ENDP
```
:::

Correcciones respecto de la publicada: la definición `mensaje db 0 dup(16)` reserva un solo byte con el valor 16 sin inicializar como se quería (lo correcto es `16 dup(0)`); sobraba una coma en `IN AL, DX,`. Además, las etiquetas `else` y `for` se renombraron a `guardar` y `copiar` para no confundirlas con palabras de C. `tiempo` no salva registros porque no usa ninguno y las banderas que modifica las restaura `IRET`.

### Ejercicio 2: máquina expendedora (julio 2026)

**Análisis.**

- **Estados:** LIBRE (esperando que confirmen), COBRANDO (aceptando monedas) y ENTREGA (el cilindro gira 5 s).
- **Timer:** 1 Hz, así que 5 min son 300 ticks y 5 s son 5 ticks. El contador se reinicia al confirmar y con cada moneda, porque los 5 minutos se cuentan "sin recibir monedas". Al pasar a ENTREGA vale 0, porque la moneda que completa el pago lo acaba de reiniciar.
- **Tipo de máquina:** la letra no dice si es dedicada, así que toda la lógica va en las rutinas.

```{.mermaid #fig-expendedora caption="Máquina de estados de la expendedora (solución propia a partir de la letra de julio de 2026). Cada transición indica el evento y las salidas."}
stateDiagram-v2
  direction TB
  [*] --> LIBRE
  LIBRE --> COBRANDO: confirmar / DISPLAY=COSTO, ticks=0
  LIBRE --> LIBRE: moneda / devolver
  COBRANDO --> COBRANDO: moneda < saldo / saldo -= valor
  COBRANDO --> ENTREGA: moneda >= saldo / guardar, CILINDRO=producto
  COBRANDO --> LIBRE: cancelar / devolver
  COBRANDO --> LIBRE: 300 ticks / guardar
  ENTREGA --> ENTREGA: moneda / devolver
  ENTREGA --> LIBRE: 5 ticks / CILINDRO=0
```

::: {.solucion etiqueta="Solución propia (C), basada en la oficial y corregida"}
```c
#define LIBRE    0
#define COBRANDO 1
#define ENTREGA  2
#define GUARDAR  0                     // bit 0 de CTRL_MONEDA
#define DEVOLVER 1
#define T_5MIN   300                   // ticks de 1 s
#define T_5SEG   5

unsigned char estado = LIBRE;
unsigned char saldo;                   // monto restante (el display es de 8 bits)
unsigned char producto;
unsigned short ticks;

void main() {
    disable();
    OUT(DISPLAY, 0);
    OUT(CTRL_CILINDRO, 0);             // todos los cilindros detenidos
    // instalar confirmar(), cancelar(), moneda() y reloj()
    enable();
    // si la máquina fuera dedicada: while (1);
}

void interrupt confirmar() {
    if (estado == LIBRE) {             // en otro estado se ignora
        producto = IN(PRODUCTO);       // válido ahora; se borra al leerlo
        saldo = COSTO_PROD;
        OUT(DISPLAY, saldo);
        ticks = 0;
        estado = COBRANDO;
    }
}

void interrupt cancelar() {
    if (estado == COBRANDO) {
        OUT(CTRL_MONEDA, DEVOLVER);    // devuelve todo lo ingresado
        OUT(DISPLAY, 0);
        estado = LIBRE;
    }
}

void interrupt moneda() {
    unsigned char valor = IN(VALOR_MONEDA);
    if (estado == COBRANDO) {
        ticks = 0;                     // los 5 min son "sin recibir monedas"
        if (valor >= saldo) {          // alcanza o supera: sin cambio
            saldo = 0;
            OUT(DISPLAY, 0);
            OUT(CTRL_MONEDA, GUARDAR); // a la caja permanente
            OUT(CTRL_CILINDRO, producto);
            estado = ENTREGA;          // ticks ya vale 0
        } else {
            saldo = saldo - valor;
            OUT(DISPLAY, saldo);
        }
    } else {
        OUT(CTRL_MONEDA, DEVOLVER);    // fuera de la etapa de pago
    }
}

void interrupt reloj() {
    if (estado == LIBRE) return;       // nada que medir
    ticks++;
    if (estado == COBRANDO && ticks >= T_5MIN) {
        OUT(CTRL_MONEDA, GUARDAR);     // las monedas pasan a la caja
        OUT(DISPLAY, 0);
        estado = LIBRE;
    } else if (estado == ENTREGA && ticks >= T_5SEG) {
        OUT(CTRL_CILINDRO, 0);
        estado = LIBRE;
    }
}
```
:::

La solución oficial (`solExAC202607.pdf`, págs. 8–9) tiene la misma estructura de estados, pero conviene no copiarla tal cual porque tiene errores:

- usa los puertos `CAJA` y `CILINDRO`, que no existen en la letra (son `CTRL_MONEDA` y `CTRL_CILINDRO`);
- escribe `if estado = LIBRE`, que es una asignación y no una comparación;
- incrementa `tick` pero compara `ticks`;
- vuelve a un estado `INICIAL` que no está definido;
- usa `moneda` como variable dentro de la rutina `moneda()`;
- declara `saldo` como `char` con signo.

En la versión de arriba, además, `reloj()` no cuenta en LIBRE para que `ticks` no desborde.

### Ejercicio 3: balanza (julio 2025)

**Análisis.** Es un **parser de protocolo**: los estados indican qué parte del mensaje se espera. La validación es triple: el mensaje tiene que terminar en ETX, el byte Estado no puede tener encendidos los bits e1, e2 o e3 (máscara `0x0E` = 0000 1110), y los dígitos tienen que ser ASCII entre `'0'` y `'9'`. Como el dígito más significativo llega último, el número se arma recorriendo el arreglo de atrás para adelante: `x = x·10 + (c − '0')`.

```{.mermaid #fig-balanza caption="Estados del receptor de la balanza (solución oficial). Cualquier error devuelve a ESPERO_STX sin tocar el display."}
stateDiagram-v2
  direction TB
  [*] --> ESPERO_STX
  ESPERO_STX --> ESPERO_ESTADO: 0x02
  ESPERO_STX --> ESPERO_STX: otro byte
  ESPERO_ESTADO --> ESPERO_PESO: byte Estado
  ESPERO_PESO --> ESPERO_TARA: 5.º byte
  ESPERO_TARA --> ESPERO_ETX: 5.º byte
  ESPERO_ETX --> ESPERO_STX: 0x03 y válido / actualizar display
  ESPERO_ETX --> ESPERO_STX: error / descartar
```

::: {.solucion etiqueta="Solución oficial (C), corregida"}
```c
#define ESPERO_STX    1
#define ESPERO_ESTADO 2
#define ESPERO_PESO   3
#define ESPERO_TARA   4
#define ESPERO_ETX    5
#define STX 0x02
#define ETX 0x03
#define ERROR_ESTADO 0x0E              // bits e1 (negativo), e2 (rango), e3 (movimiento)

unsigned char estado = ESPERO_STX;
unsigned char byteEstado, cant;
char peso[5], tara[5];                 // [4] es el dígito más significativo

void main() {
    disable();
    for (int n = 0; n < 5; n++)
        OUT(PESO_NETO + n, 0);         // display apagado hasta el primer dato válido
    // instalar datoBalanza()
    enable();
}                                      // no dedicada: retorna

int esDigito(char c) { return c >= '0' && c <= '9'; }

int valor(char v[5]) {                 // el más significativo llegó último
    int x = 0;
    for (int i = 4; i >= 0; i--)
        x = x * 10 + (v[i] - '0');
    return x;
}

void interrupt datoBalanza() {
    unsigned char b = IN(BALANZA);
    switch (estado) {
    case ESPERO_STX:
        if (b == STX) estado = ESPERO_ESTADO;
        break;
    case ESPERO_ESTADO:
        byteEstado = b; cant = 0; estado = ESPERO_PESO;
        break;
    case ESPERO_PESO:
        peso[cant++] = b;
        if (cant == 5) { cant = 0; estado = ESPERO_TARA; }
        break;
    case ESPERO_TARA:
        tara[cant++] = b;
        if (cant == 5) estado = ESPERO_ETX;
        break;
    case ESPERO_ETX:
        estado = ESPERO_STX;           // pase lo que pase, espero otro mensaje
        if (b != ETX || (byteEstado & ERROR_ESTADO)) break;
        for (int i = 0; i < 5; i++)
            if (!esDigito(peso[i]) || !esDigito(tara[i])) return;
        int neto = valor(peso) - valor(tara);   // tara < peso: neto >= 0
        for (int i = 0; i < 5; i++) {  // i = 0: dígito menos significativo
            int encendido = (neto != 0 || i == 0);  // un único 0 si neto == 0
            int d = neto % 10;
            neto = neto / 10;
            OUT(PESO_NETO + i, encendido ? (0x80 | digito7Segmentos(d)) : 0);
        }
        break;
    }
}
```
:::

Correcciones respecto de la publicada (`solExAC202507.pdf`, págs. 11–12):

- **El cálculo del peso está mal:** el bucle asigna `pesoBruto = (bytesPeso[i] – '0')` y después lo multiplica por 10, así que se queda solo con el último dígito por 10. Lo correcto es acumular `x = x*10 + dígito`.
- `encendido << 7 + digito7Segmentos(d)` se evalúa como `encendido << (7 + …)`, porque `+` tiene más precedencia que `<<`. Hay que escribir `(encendido << 7) | …`.
- Usa `bytesControl` y `PESO_LEIDO`, que no están declarados, en lugar de `byteControl` y `PESO_NETO`.
- El comentario dice "bits 2, 3 o 4", pero la máscara `0x0E` corresponde a los bits 1, 2 y 3.
- Falta apagar el display en `main` ("debe permanecer apagado mientras no se reciban datos válidos").

La validación de dígitos ASCII es un agregado propio a partir de "Se debe validar el formato del mensaje".

**Verificación.** Con peso `01234` (llega como `'4','3','2','1','0'`) y tara `00880`, el neto es 354: se encienden los displays 0, 1 y 2 con 4, 5 y 3, y los displays 3 y 4 quedan apagados. Con neto 0 se ve un único 0. Un mensaje con el bit e3 en 1 o sin ETX no cambia el display.

# Para practicar

| Consigna | Dónde está | Solución |
|---|---|---|
| Examen 13/02/2025, Problema 2: letrero de LEDs con texto desplazable (timer de 400 kHz, teclado por interrupción) | `Pruebas_anteriores/…/2025/solExAC202502.pdf` | oficial, en el mismo PDF |
| Examen 15/12/2025, Problema 2: velocidad crucero con radar (máquina dedicada) | `…/2025/solExAC202512.pdf` | oficial, en el mismo PDF |
| Taller 9 (2026), Ejercicio 2: caminador Fit-Flop (máquina dedicada) | `Temario/12_Entrada_Salida_e_Interrupciones/taller09.pdf` | no está en el repo |
| Taller 10 (2026), Ejercicio 2: grúa de peluches, en C y 8086 (interrupciones 9 y 33) | `…/taller10.pdf` | no está en el repo |
| Práctico 9 (2026), Ejercicios 1–8 (teclado, bomba, prioridades, concentrador, iluminación, gas, caja fuerte) | `…/Letra-Interrupciones.pdf` | el Ej. 7 está resuelto en OpenFING (Práctico 2020, P9 ej. 1 y 7) |
| Práctico 10 (2026), preguntas teóricas y Ejercicios 0.1–5 (compilar a 8086) | `…/Practico10.pdf` | el Ej. 3 está resuelto en OpenFING (Práctico 2020, P10 ej. 3) |
| Ejercicio PropelLED | `…/Ejercicio PropelLED-letra.pdf` | `…/Ejercicio PropelLED.pdf` |
| Examen 22/02/2016 | `…/letlExAC201602.pdf` | solo letra |
| Exámenes 2020–2024 con E/S: feb. y jul. 2020; simulacro, feb., mar., jul. y dic. 2021; feb. y jul. 2022; feb., jul. y dic. 2023; feb. 2024 | `Pruebas_anteriores/…/20AA/` | oficial, en cada PDF |

: Problemas reales para practicar (ubicaciones según el índice por temas y las carpetas del repo).

**Preguntas teóricas típicas, con su respuesta corta.**

- *¿Qué contexto salva el 8086 al atender una interrupción?* (Taller 10, ej. 1 a). Salva FLAGS, CS e IP, en ese orden, en el stack; además pone IF y TF en 0.
- *¿Qué hace `IRET`?* (Taller 10, ej. 1 b). Desapila IP, CS y FLAGS. Al restaurar FLAGS vuelve a dejar IF como estaba.
- *¿Qué debe salvar el programador y cuándo no hace falta?* (Taller 10, ej. 1 c). Debe salvar todos los registros que modifique la rutina. No hace falta si la máquina es dedicada y el equipo acordó qué registros usa cada parte.
- *¿Qué pasa si llega una interrupción durante una rutina?* (Taller 10, ej. 1 d). Por defecto no se atiende, porque IF = 0, y queda pendiente hasta el `IRET`. Si la rutina ejecutó `STI`, se atiende si su prioridad es igual o mayor a la de la que se está atendiendo.
- *¿Dónde está el vector y para qué sirve?* (Práctico 10, a). Está en las direcciones 0 a 1023 y guarda, para cada número de interrupción, el segmento y el desplazamiento de su rutina.
- *¿Para qué sirve el controlador de interrupciones?* (Práctico 9, b). Permite conectar varios dispositivos que no implementan INTA a una única INT de la CPU. Al recibir INTA, pone en el bus el identificador configurado para cada IRQ y además maneja las prioridades.
- *¿Hay prioridad en daisy chain?* (Práctico 9, c). Sí, implícita: gana el controlador más cercano a la CPU en la cadena de INTA.

# Resumen de una página

::: clave
- **Interrupción:** el hardware de E/S cambia el flujo de ejecución, de forma asincrónica, para ejecutar una rutina de servicio. Se prefiere al polling porque no desperdicia la CPU en bucles de espera.
- **La CPU, al aceptar:** termina la instrucción, salva IP (y en Intel también FLAGS y CS), identifica al controlador, toma la dirección del vector, enmascara las interrupciones y salta.
- **Nivel o flanco:** por flanco se pierden pedidos en OR cableado si la rutina sale sin que INT haya vuelto a 0.
- **Identificación:** por líneas independientes, INT/INTA en cadena (prioridad por posición), el 8259 o por software (recorrido lineal, por tabla o round-robin).
- **Enmascarar** (IF, `CLI`/`STI`, global) no es lo mismo que **deshabilitar** (bit del controlador, selectivo). NMI no se puede enmascarar.
- **No dedicada:** salvar registros, `disable()` antes de instalar, lógica en las rutinas, `main` termina. **Dedicada:** `while (1)`, se puede no salvar.
- **8086:** el vector está en 0–1023 y la entrada n en `4·n` (primero el desplazamiento, después el segmento); `INT` hace `PUSHF`, `PUSH CS`, `PUSH IP` con IF = TF = 0; `IRET` desapila al revés; `IN`/`OUT` con el puerto en DX; las variables se acceden con `CS:`.
- **Método:** inventario de puertos → dedicada o no → máquina de estados → ticks = plazo × frecuencia → variables → `main` → rutinas → repaso contra la letra.
:::

# Fuentes

- **N15.** Notas de Teórico 15, *Entrada/Salida*, versión 4.4 (2026), §§15.2 y 15.5.2. `Material_Curso/Temario/12_Entrada_Salida_e_Interrupciones/Notas_15_Entrada_y_Salida_2026_v4.4.pdf`. *Uso:* buses, E/S aislada y mapeada, registros.
- **N16.** Notas de Teórico 16, *Interrupciones* (archivo `Notas_16_Interrupciones_2026_v4.6.pdf`; la portada dice versión 4.4 – 2026), §§16.2–16.9. *Uso:* toda la teoría de interrupciones.
- **N8086-3.** Notas 8086, parte 3: Interrupciones y DMA (2017). `Temario/11_Arquitectura_Intel_x86/Notas_8086_Parte3_Interrupciones_y_DMA_2017.pdf`. *Uso:* vector, 8259, IF, comparación aislada/mapeada.
- **CART.** Cartilla Intel del curso, filas INT, IRET, PUSHF y POPF. `Temario/11_Arquitectura_Intel_x86/cartillaIntel.pdf`. *Uso:* semántica de las instrucciones.
- **P9, P10.** Práctico 9 (2026) `Letra-Interrupciones.pdf`; Práctico 10 (2026) `Practico10.pdf`. *Uso:* notación `in`/`out`/`enable`/`disable`, preguntas.
- **PP10.** Presentación del Práctico 10 (2026), `Presentacion-practico10.pdf`. *Uso:* patrón de instalación.
- **T9, T10.** Talleres 9 y 10 (2026), `taller09.pdf`, `taller10.pdf`. *Uso:* preguntas teóricas y práctica.
- **OF-P9.** OpenFING, Práctico 2020, Práctico 9, ejercicios 1 y 7, `Material_Curso/OpenFING/Practico_2020/2020_practico_09_ej01_ej07.md`, bloques 00:45:26–00:50:25 y 00:55:29–01:00:29. *Uso:* dedicada o no dedicada, `disable()`, dónde va la lógica.
- **OF-P10.** OpenFING, Práctico 2020, Práctico 10, ejercicio 3, `2020_practico_10_ej03.md`, bloques 00:35:18–00:40:17 y 00:45:19–00:52:23. *Uso:* `CS:` en las rutinas, vector, deshabilitar al instalar.
- **E2602, E2607, E2507, E2512, E2502.** Exámenes del 11/02/2026, 23/07/2026, 23/07/2025, 15/12/2025 y 13/02/2025, letras y soluciones oficiales, `Material_Curso/Pruebas_anteriores/Letras y soluciones - Exámenes Anteriores-20261125/`. *Uso:* ejercicios resueltos y conteo.

Las transcripciones de OpenFING son automáticas: se usan como aporte docente parafraseado, no como cita textual.

**Verificación:** `Proyecto/Verificaciones/V6_01_ES_Interrupciones/verif_01.c` (gcc, tres simulaciones de eventos). **Pendiente:** ejecutar el 8086 del ejercicio 1 en un simulador; el ArquiSim del curso (`Temario/11_Arquitectura_Intel_x86/Simulador Arquisim/`) usa otro dialecto de ensamblador.
