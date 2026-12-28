# Interrupciones

## La idea

Con **polling** (en el curso, "poleo") el programa pregunta una y otra vez al controlador si tiene algo. Las Notas lo muestran con una terminal: a 5 teclas por segundo y una CPU de 1 MIPS, de las 200.000 instrucciones disponibles entre tecla y tecla solo se usan unas 1000 para procesarla; el resto se pierde esperando [N16, §16.2.1].

Con **interrupciones**, el controlador **avisa** cuando necesita a la CPU.

> Una interrupción consiste en un mecanismo que provoca la alteración del orden lógico de ejecución de instrucciones como respuesta a un evento externo, generado por el hardware de entrada/salida en forma asincrónica al programa que está siendo ejecutado y fuera de su control. [N16, §16.3]

| Palabra clave | Qué quiere decir |
|---|---|
| **alteración** | la próxima instrucción no es la que apunta `IP` sino la primera de la rutina de servicio |
| **externo** | lo genera el hardware de E/S, no el programa |
| **asincrónico** | puede llegar entre dos instrucciones cualesquiera |

: Las tres ideas de la definición.

En el 8086 hay tres orígenes [N8086-3]: de **hardware** (dispositivos de E/S), **internas** (por ejemplo división entre cero en `DIV`) y de **software** (instrucción `INT n`, llamadas al sistema). Además está la **NMI**, que no se puede enmascarar.

## El pedido: nivel o flanco

El controlador tiene una salida (INT, INTR o IRQ) que vale **1 mientras tiene un pedido pendiente**; suele ser el reflejo de un bit de su registro de ESTADO. Baja a 0 cuando la rutina hace lo que el controlador considera "pedido atendido" (leer el dato, leer el estado o escribir un registro, según el dispositivo). La CPU mira su entrada INT **al terminar cada instrucción** [N16, §16.4].

### Nivel o flanco

| Detección | La CPU ve un pedido cuando… | Consecuencia |
|---|---|---|
| por **nivel** | la entrada INT **está** en 1 | si al terminar la rutina INT sigue en 1, se vuelve a entrar enseguida: no se pierde nada, pero la rutina tiene que "bajar" el pedido |
| por **flanco** | la entrada INT **pasa** de 0 a 1 | un pedido que llega mientras la línea ya está en 1 no produce flanco y **se pierde** |

: Nivel y flanco [N16, §§16.4.1–16.4.2].

### El problema del flanco con OR cableado

Si varios controladores comparten una sola línea (sus salidas unidas en **OR cableado**), la línea vale 1 mientras **alguno** tenga un pedido.

![A pide y se atiende. B pide mientras la línea sigue en 1 por A: no hay flanco. Cuando la rutina atiende solo a A, la línea queda en 1 por B y ya no habrá ningún flanco nuevo.](figuras/flanco.svg)

Si la rutina atiende solo al primero que encuentra y termina, **B queda sin atender y la línea nunca vuelve a 0**: no hay más flancos y **todo el mecanismo se bloquea** [N16, §16.6.2]. La solución es que la rutina se asegure de que la línea **estuvo en 0** antes de salir: seguir recorriendo los controladores hasta que **ninguno** tenga pedido pendiente.

## Quién interrumpió

| Mecanismo | Cómo funciona | Prioridad |
|---|---|---|
| líneas INT independientes | una entrada por controlador (SPARC las tiene codificadas en 4 bits) | la que fije la CPU |
| INT/INTA en cadena (*daisy chain*) | una sola INT en OR cableado; la CPU responde INTA, que pasa de controlador en controlador; el primero con pedido corta la cadena y pone su identificador en el bus de datos | gana el más cercano a la CPU |
| **controlador de interrupciones** (8259) | recibe varias IRQ, pide a la CPU por INTR y, al recibir INTA, pone en el bus el número configurado para esa IRQ | configurable |
| por software | todos en OR a una INT; la rutina recorre los registros de estado buscando el bit de pedido | la del recorrido: fija, con tabla o *round-robin* |

: Formas de identificar al controlador [N16, §16.6 y §16.8.1].

El 8259 se configura con registros: el **número** (identificador) de cada IRQ, las **prioridades** y si cada entrada es por **flanco o nivel** [N8086-3].

## Qué pasa cuando llega una interrupción

Las Notas describen lo que hace la CPU [N16, §16.5]: termina la instrucción en curso, **salva IP** (Intel además salva FLAGS y CS), **identifica** al controlador, obtiene la **dirección de la rutina**, **enmascara** las interrupciones y salta.

Con el 8086 y un 8259 [N8086-3; CART, fila `INT`]:

![Secuencia completa, desde el pedido hasta la vuelta con IRET.](figuras/timeline.svg)

| Paso | Quién | Qué pasa |
|---:|---|---|
| 1 | dispositivo | sube su IRQ |
| 2 | 8259 | si esa IRQ no está enmascarada y no hay otra de mayor prioridad en curso o pendiente, sube **INTR** |
| 3 | 8086 | termina la instrucción en curso |
| 4 | 8086 | si **IF = 1**, acepta y responde **INTA** (si IF = 0, el pedido espera) |
| 5 | 8259 | pone el **número n** en el bus de datos |
| 6 | 8086 | `PUSHF` (salva FLAGS) |
| 7 | 8086 | pone **IF = 0** y **TF = 0** |
| 8 | 8086 | `PUSH CS`, `PUSH IP` (IP de la instrucción que iba a seguir) |
| 9 | 8086 | `IP = Mem[4n]`, `CS = Mem[4n + 2]` (lee el vector) |
| 10 | rutina | salva lo que usa, atiende, restaura y ejecuta `IRET` |
| 11 | 8086 | `IRET`: `POP IP`, `POP CS`, `POPF` → vuelve al programa con las banderas de antes (IF = 1 otra vez) |

: Una interrupción de hardware hace lo mismo que `INT n` con el n que dio el 8259.

Stack al entrar a la rutina (6 bytes):

| Dirección | Contenido |
|---|---|
| `SS:SP` | IP de retorno |
| `SS:SP + 2` | CS de retorno |
| `SS:SP + 4` | FLAGS del programa interrumpido (con IF = 1) |

: Por eso la rutina termina con `IRET` y no con `RET`: `RET` (far) desapilaría IP y CS pero dejaría FLAGS en el stack.

::: clave
**¿Quién vuelve a habilitar las interrupciones?** Nadie lo hace "a mano": `IRET` restaura FLAGS, que se había guardado con IF = 1. Dentro de la rutina, IF = 0 salvo que la rutina haga `STI` [N8086-3, "¿Quién habilita interrupciones?"].
:::

## Contexto: por qué salvar registros

La interrupción puede caer **entre dos instrucciones cualesquiera** del programa. Si la rutina cambia un registro y no lo restaura, el programa interrumpido sigue con un valor que nunca puso:

```asm
; programa interrumpido
    MOV  AX, [precio]          ; AX = precio
                               ; <-- llega la interrupción acá
    ADD  AX, [iva]             ; usa un AX que ya no es el suyo
```

```asm
; rutina que NO salva AX ni DX
    MOV  DX, ESTADO
    IN   AL, DX                ; pisa AL (y por lo tanto AX)
    IRET                       ; vuelve con AX y DX cambiados
```

El 8086 salva **solo FLAGS, CS e IP**; todo lo demás lo salva la rutina con `PUSH` al entrar y `POP` (en orden inverso) antes de `IRET` [N16, §16.9.1; N8086-3]. Eso incluye registros que "solo se usan para un `OUT`", como `AX` y `DX`.

## Vector de interrupciones

- Ocupa las direcciones físicas **0x00000 a 0x003FF** (0 a 1023): **256 entradas de 4 bytes** [N8086-3].
- La entrada `n` está en la dirección **4·n**: primero el **desplazamiento** (va a IP) y después el **segmento** (va a CS). Como es *little endian*, cada uno con su byte bajo primero.

| n | IP (desplazamiento) en | CS (segmento) en |
|---:|---:|---:|
| 0 (división) | 0x000 | 0x002 |
| 8 | 4·8 = 32 = 0x020 | 34 = 0x022 |
| 40 | 4·40 = 160 = 0x0A0 | 162 = 0x0A2 |
| n | 4·n | 4·n + 2 |

: Cálculo de la entrada. Los números 8 y 40 son los del examen de febrero de 2026.

### Partir una dirección física en segmento y desplazamiento

Si la letra da la dirección **física** de la rutina, hay que escribir en el vector un par `CS:IP` que dé esa dirección. **Hay muchos pares posibles** (§[Memoria segmentada](#memoria-segmentada)). Dos elecciones cómodas:

| Elección | Cómo | Ejemplo con 0x41024 |
|---|---|---|
| desplazamiento mínimo | CS = los 4 primeros dígitos, IP = el último | CS = 0x4102, IP = 0x0004 |
| segmento "redondo" | CS = 0x4000, IP = 0x41024 − 0x40000 | CS = 0x4000, IP = 0x1024 |
| cualquier otra | elegir IP ≤ 0xFFFF que termine en la misma cifra que la dirección; CS = (dirección − IP) / 16 | CS = 0x3200, IP = 0xF024 |

: La dirección 0x41024 es la del Práctico 10, ejercicio 1 B [P10].

En memoria quedaría, por ejemplo para n = 8 y CS:IP = 0x4102:0x0004:

| Dirección | 0x20 | 0x21 | 0x22 | 0x23 |
|---|---|---|---|---|
| Byte | 04 | 00 | 02 | 41 |
| Qué es | IP bajo | IP alto | CS bajo | CS alto |

## Instalar una rutina

```asm
    CLI                          ; 1. nadie interrumpe la instalación
    XOR  AX, AX                  ;    AX = 0
    MOV  ES, AX                  ;    ES = 0: segmento del vector
    MOV  WORD PTR ES:[4*N], OFFSET rutina
                                 ; 2. desplazamiento (IP) en 4·N
    MOV  WORD PTR ES:[4*N+2], SEGMENT rutina
                                 ;    segmento (CS) en 4·N + 2
    STI                          ; 3. recién ahora se habilita
```

Es la forma de las soluciones oficiales y de la presentación del Práctico 10 [E2602; PP10]. `OFFSET` y `SEGMENT` son operadores del ensamblador del curso [N8086-3].

::: clave
**Por qué el orden es `CLI` → escribir → `STI`.** El vector se escribe en **dos** instrucciones. Si la interrupción N llega cuando ya se escribió el desplazamiento nuevo pero todavía está el segmento viejo, la CPU salta a una dirección mezclada (basura). Con IF = 0 el pedido espera; con `STI` se atiende ya con la entrada completa. Las Notas lo dicen así: "las rutinas y los punteros deben instalarse antes de habilitar las interrupciones" [N8086-3].
:::

## Variables de las rutinas: `CS:[…]`

::: docente
**Por qué `CS:[variable]`.** Cuando empieza la rutina, lo único que se sabe con certeza es **CS**, porque lo acaba de cargar el vector. DS pudo haberlo cambiado el programa interrumpido. Si se acuerda que las variables están en el mismo segmento que el código, se accede con el prefijo `CS:` (por ejemplo `INC BYTE PTR CS:[tics]`) y funciona aunque alguien haya cambiado DS. [OF-P10, 00:35:18–00:40:17; P10, pregunta e]
:::

## Habilitar, enmascarar, prioridades

| Mecanismo | Alcance | Cómo |
|---|---|---|
| **enmascaramiento** (global) | todas las interrupciones enmascarables | bit **IF**: `CLI`/`STI` en 8086, `disable()`/`enable()` en C |
| **deshabilitación** (selectiva) | un controlador | bit MASK_INT en su registro de CONTROL: `salida INT = bit INT de ESTADO AND MASK_INT` |
| **NMI** | — | no se puede enmascarar; para fallas de alimentación o error de paridad de memoria |

: [N16, §16.7; N8086-3].

- La CPU **pone IF = 0 al entrar** a la rutina; `IRET` restaura el valor anterior.
- Al **encender**, la CPU arranca con las interrupciones **enmascaradas** [N16, §16.7].
- Con pedidos simultáneos decide la **prioridad**. Si la rutina hace `STI`, solo se acepta un pedido de nivel igual o mayor al que se atiende; el 8259 lleva ese nivel en su registro ISR [N16, §16.8].

## Máquina dedicada o no dedicada

| | Máquina **no dedicada** | Máquina **dedicada** |
|---|---|---|
| Qué corre | muchos programas (por ejemplo, un sistema operativo) | solo tu programa |
| Interrupciones al instalar | **hay que deshabilitarlas** primero: no sabés cómo las dejó el sistema | ya arrancan deshabilitadas (igual hay que habilitarlas al final) |
| `main` | instala, inicializa, habilita y **termina** | instala, inicializa, habilita y queda en `while (1)` |
| Dónde va la lógica | **toda en las rutinas de interrupción** | en `main`, en las rutinas o repartida |
| Registros en las rutinas | salvar **todo** lo que se toque | se pueden acordar reglas para no salvar |
| Polling de un dispositivo sin interrupción | dentro de la rutina de un timer | en el `while (1)` de `main` o en un timer |

: Comparación [N16, §§16.9.1–16.9.2; OF-P9, 00:45:26–01:00:29].

::: docente
**Práctico 2020, OpenFING.** En una máquina no dedicada "antes de este código se ejecutó otra cosa", por ejemplo el sistema operativo: por eso hay que llamar a `disable()` antes de instalar. Y `main` no puede quedar en un bucle infinito, porque ocuparía el 100 % de la CPU: la lógica tiene que estar sí o sí en las interrupciones. [OF-P9, 00:45:26–00:50:25 y 00:55:29–01:00:29]
:::

## Ejemplo completo: el LED de las Notas

::: {.consigna etiqueta="Ejercicio · Notas 8086, parte 3 (2017)"}
Se desea controlar un LED conectado al bit menos significativo del byte de E/S de solo escritura `ES_LED`, de modo que permanezca por siempre un segundo prendido y otro segundo apagado. El procesador no está dedicado a esta aplicación. La interrupción de TIMER es la 08h (elemento de índice 8 dentro del vector de interrupciones), y se ejecuta 18 veces por segundo.
:::

Análisis: el puerto es de **solo escritura**, así que se guarda una copia del valor en `led`. Un segundo son **18 tics**. Como la máquina no es dedicada, toda la lógica va en la rutina y `main` termina.

::: {.solucion etiqueta="Solución propia en C"}
```c
char tics = 0;                      // tics desde el último cambio (0..17)
char led  = 0;                      // copia de ES_LED: el puerto no se puede leer

void interrupt timer() {            // se ejecuta 18 veces por segundo
    tics++;
    if (tics == 18) {               // pasó un segundo
        tics = 0;
        led = led ^ 1;              // invierto el bit 0
        out(ES_LED, led);
    }
}

void main() {
    disable();                      // no dedicada: no sé cómo están las interrupciones
    // instalar timer() en la entrada 8 del vector
    led = 0;
    out(ES_LED, led);               // empieza apagado
    enable();
}                                   // termina: la lógica está en la rutina
```
:::

::: {.solucion etiqueta="Solución propia en 8086 (verificada en el emulador: tras 18 tics escribe 1, tras 36 escribe 0)"}
```asm
tics    db 0                                ; char tics
led     db 0                                ; char led

main    PROC
    CLI                                 ; disable()
    XOR  AX, AX
    MOV  ES, AX                         ; ES = 0: segmento del vector
    MOV  WORD PTR ES:[32], OFFSET timer ; 4·8 = 32: desplazamiento
    MOV  WORD PTR ES:[34], SEGMENT timer; 4·8 + 2 = 34: segmento
    MOV  BYTE PTR CS:[led], 0           ; led = 0
    MOV  DX, ES_LED
    MOV  AL, 0
    OUT  DX, AL                         ; out(ES_LED, 0)
    STI                                 ; enable()
    RET                                 ; no dedicada: termina
main    ENDP

timer   PROC FAR
    PUSH AX                             ; salvo lo que uso
    PUSH DX
    INC  BYTE PTR CS:[tics]             ; tics++
    CMP  BYTE PTR CS:[tics], 18
    JNE  fin                            ; todavía no pasó un segundo
    MOV  BYTE PTR CS:[tics], 0          ; tics = 0
    XOR  BYTE PTR CS:[led], 1           ; led ^= 1
    MOV  AL, CS:[led]
    MOV  DX, ES_LED
    OUT  DX, AL                         ; out(ES_LED, led)
fin:    POP  DX                             ; orden inverso
    POP  AX
    IRET                                ; restaura IP, CS y FLAGS
timer   ENDP
```
:::

Consumo de stack de cada interrupción del timer: 6 bytes (FLAGS, CS, IP) + 4 bytes (AX, DX) = **10 bytes** (medido en el emulador).

## Errores frecuentes

::: ojo
- Terminar la rutina con `RET` en lugar de `IRET`.
- Usar registros sin salvarlos (también `AX` y `DX` "solo para un `OUT`").
- Acceder a variables con `DS` en lugar de `CS`.
- Escribir la entrada en `ES:[n]` en lugar de `ES:[4·n]`, o invertir desplazamiento y segmento.
- Instalar con las interrupciones habilitadas.
- En `IN`/`OUT`, olvidar que la dirección va en `DX` y el dato en `AL` (byte) o `AX` (palabra).
- Leer dos veces un puerto que "se borra al leerlo": se lee una vez y se guarda en una variable.
- Leer un puerto de solo escritura para saber qué tiene: hay que llevar una copia en una variable.
:::
