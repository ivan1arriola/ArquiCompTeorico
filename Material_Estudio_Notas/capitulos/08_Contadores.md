# Contadores {#nota-08}

<!-- Fuente: Material_Curso/Temario/06_Memorias/Notas_08_Contadores_2026_v5.pdf -->

<!-- Nota 08, p. 1 (portada) -->

::: portada
Departamento de Arquitectura Instituto de Computación

Universidad de la República

Montevideo - Uruguay

**Notas de Teórico**

**Contadores**

**Arquitectura de Computadoras**

(Versión 5 - 2026)

:::

<!-- Nota 08, p. 2 -->

## 8 CONTADORES

### 8.1 Contadores

Ahora nos concentraremos en un caso particular de circuito secuencial: el *contador*. El contador es un circuito cuyas salidas representan, en un código binario dado, la cuenta de la cantidad de cambios en su entrada, módulo su capacidad. Usualmente se utilizan contadores binarios (que usan el código binario para representar números naturales) aunque se pueden diseñar contadores que utilicen el código Gray, el entrelazado 2 de 5, el decimal empaquetado o cualquier otro que se pueda considerar. Normalmente cuentan las transiciones de la entrada de 0 a 1 (flancos ascendentes). No tienen que empezar en 0, ni su módulo tiene porqué ser una potencia de 2.

**8.1.1 Contador en base a Flip-Flops T**

La manera más simple de construir un contador es a partir de flip-flops T, de la siguiente manera:

![](img/08_Contadores/n08-p002-fig-01.png){width=100%}

Para analizar el comportamiento del circuito supongamos que inicialmente todas las salidas de los FF están en 0.

Al pasar la entrada ENT de 0 a 1 generará un flanco ascendente en la entrada de reloj del primer flip-flop por lo que su salida Q0 pasará a 1. Esto a su vez generará un flanco ascendente en la entrada de reloj del segundo flip-flop, llevando su salida Q1 a 1, lo que genera otro flanco en el tercer flip-flop y algo análogo ocurre con el cuarto flip-flop. Esto quiere decir que la situación luego del primer flanco es:

|   | Q3 | Q2 | Q1 | Q0 |
|---|---|---|---|---|
| Inicial | 0 | 0 | 0 | 0 |
| Primer flanco | 1 | 1 | 1 | 1 |

Al ocurrir el segundo flanco el primer flip-flop vuelve a cambiar, pero no genera un flanco ascendente en la entrada de reloj del segundo, por lo que éste queda incambiado, lo mismo que el resto de la cascada.

<!-- Nota 08, p. 3 -->

Hasta entonces la secuencia es:

|   | Q3 | Q2 | Q1 | Q0 |
|---|---|---|---|---|
| Inicial | 0 | 0 | 0 | 0 |
| Primer flanco | 1 | 1 | 1 | 1 |
| Segundo flanco | 1 | 1 | 1 | 0 |

Al llegar el tercer flanco en la entrada ENT el primer flip-flop vuelve a cambiar su salida, la que pasa a 1. Esto sí genera un nuevo flanco ascendente en el segundo flip-flop que lleva a cambiar su salida Q1 de 1 a 0. Como esto no genera un flanco ascendente, el resto de los flip-flops permanece igual.

|   | Q3 | Q2 | Q1 | Q0 |
|---|---|---|---|---|
| Inicial | 0 | 0 | 0 | 0 |
| Primer flanco | 1 | 1 | 1 | 1 |
| Segundo flanco | 1 | 1 | 1 | 0 |
| Tercer flanco | 1 | 1 | 0 | 1 |

En el siguiente flanco ascendente (cuarto) de la entrada ENT vuelve a cambiar Q0, pero como pasa de 1 a 0 el resto sigue igual. Pero al próximo (quinto) Q0 pasa de 0 a 1, generando un flanco a la entrada del segundo flip-flop, lo que mueve a Q1 de 0 a 1 y esto representa un flanco ascendente en la entrada del tercer flip-flop que, entonces, cambia de 1 a 0. Notar que el cuarto flip-flop no se modifica.

|   | Q3 | Q2 | Q1 | Q0 |
|---|---|---|---|---|
| Inicial | 0 | 0 | 0 | 0 |
| Primer flanco | 1 | 1 | 1 | 1 |
| Segundo flanco | 1 | 1 | 1 | 0 |
| Tercer flanco | 1 | 1 | 0 | 1 |
| Cuarto flanco | 1 | 1 | 0 | 0 |
| Quinto flanco | 1 | 0 | 1 | 1 |

El análisis continúa de la misma manera hasta llegar al dieciseisavo flanco quedando:

|   | Q3 | Q2 | Q1 | Q0 |
|---|---|---|---|---|
| Inicial | 0 | 0 | 0 | 0 |
| Primer flanco | 1 | 1 | 1 | 1 |
| Segundo flanco | 1 | 1 | 1 | 0 |
| Tercer flanco | 1 | 1 | 0 | 1 |
| Cuarto flanco | 1 | 1 | 0 | 0 |
| Quinto flanco | 1 | 0 | 1 | 1 |
| Sexto flanco | 1 | 0 | 1 | 0 |
| Séptimo flanco | 1 | 0 | 0 | 1 |
| Octavo flanco | 1 | 0 | 0 | 0 |
| Noveno flanco | 0 | 1 | 1 | 1 |
| Décimo flanco | 0 | 1 | 1 | 0 |
| Onceavo flanco | 0 | 1 | 0 | 1 |
| Doceavo flanco | 0 | 1 | 0 | 0 |
| Treceavo flanco | 0 | 0 | 1 | 1 |
| Catorceavo flanco | 0 | 0 | 1 | 0 |
| Quinceavo flanco | 0 | 0 | 0 | 1 |
| Dieciseisavo flanco | 0 | 0 | 0 | 0 |

Notemos que al cabo de 16 flancos llegamos a la misma condición inicial, por lo que

<!-- Nota 08, p. 4 -->

a partir de ese momento la secuencia se repetirá.

Si observamos la tabla que quedó notamos enseguida que las salidas Q3, Q2, Q1, Q0 forman un numero en binario de 4 bits que va disminuyendo desde 1111 (15) hasta 0000 (0) en forma cíclica (llegado a 0 luego vuelve a 15 y comienza de nuevo a disminuir). Por tanto el circuito formado por los flip-flops T conectados de esa manera se comporta como un *contador binario descendente* de 4 bits.

Para tener un número mayor de bits (y por tanto mayor capacidad de cuenta) basta con agregar más flip-flops T conectados de manera análoga. Por cada flip-flop que se agrega se duplica la capacidad de cuenta.

Si quisiéramos que la cuenta fuera ascendente deberíamos usar el siguiente

![](img/08_Contadores/n08-p004-fig-02.png){width=92%}

**8.1.2 Contador en base a Flip-Flops D**

En esta sección presentaremos una metodología para el diseño de contadores usando flipflops tipo D sincrónicos por flanco, estos circuitos serán un contadores de flancos (transiciones de 0 a 1) de la entrada.

Usualmente se utilizan contadores binarios (que usan el código binario para representar números naturales) aunque se pueden diseñar contadores que utilicen el código Gray, el entrelazado 2 de 5, el decimal empaquetado o cualquier otro que se pueda considerar.

Para analizar como diseñar un contador en base a flip-flops tipo D vamos a proponernos construir un contador ascendente que cuente en código Gray entre 1 y 10. Si bien es un ejemplo particular la metodología que desarrollaremos se puede aplicar al diseño de cualquier otro contador.

Dada la especificación lo primero a determinar es la cantidad de flip-flops necesarios. Para ello veamos como se va construyendo un código Gray:

![](img/08_Contadores/n08-p004-fig-03.png){width=20%}

<!-- Nota 08, p. 5 -->

![](img/08_Contadores/n08-p005-fig-04.png){width=20%}

Notar que el código se genera espejando lo ya hecho hasta los lugares potencia de dos (indicados por las líneas punteadas) agregándole un 1 delante. Si tomamos, arbitrariamente, que el primer código representa el 0, nos queda la siguiente tabla de codificación:

![](img/08_Contadores/n08-p005-fig-05.png){width=20%}

Para el caso que nos ocupa tomamos los códigos binarios desde el 1 al 10. Obviamente, y como era de esperar, precisamos 4 dígitos para representar los códigos Gray de estos números, por lo que nuestro contador requiere de 4 flip-flops.

El siguiente paso en escribir una tabla que nos indique en función del valor actual de los FF (Q3, Q2, Q1, Q0), cuál debe ser el nuevo valor de forma que el circuito se comporte como deseamos:

![](img/08_Contadores/n08-p005-fig-06.png){width=37%}

|   | Actuales | Nuevos1 |
|---|---|---|
|   | Q3Q2Q1Q0 | Q3Q2Q1Q0 |
| 1 | 0 0 0 1 | 0 0 1 1 |
| 2 | 0 0 1 1 | 0 0 1 0 |
| 3 | 0 0 1 0 | 0 1 1 0 |
| 4 | 0 1 1 0 | 0 1 1 1 |
| 5 | 0 1 1 1 | 0 1 0 1 |
| 6 | 0 1 0 1 | 0 1 0 0 |
| 7 | 0 1 0 0 | 1 1 0 0 |
| 8 | 1 1 0 0 | 1 1 0 1 |
| 9 | 1 1 0 1 | 1 1 1 1 |
| 10 | 1 1 1 1 | 0 0 0 1 |

Recordando que la ecuación característica de los flip-flops tipo D es Q~n+1~ = D~n~, esto es que el nuevo valor de la salida del flip-flop corresponde al valor actual de la entrada, para lograr los nuevos valores indicados en la tabla para los Qj, basta con colocar en su entrada

1 Notar que por haber elegido un numero de cuenta que no es potencia de 2, el código no queda cíclico en Gray, pues en la transición de 10 a 1 no se respeta que solo cambie un bit.

<!-- Nota 08, p. 6 -->

actual esos valores.

De esta manera nos queda una tabla de verdad de un circuito combinatorio, cuyas entradas son los valores actuales de los Qj y sus salidas son los valores actuales de Dj necesarios para lograr la transición deseada.

Tenemos entonces la siguiente tabla de verdad del circuito combinatorio:

| Q3 | Q2 | Q1 | Q0 | D3 | D2 | D1 | D0 |
|---|---|---|---|---|---|---|---|
| 0 | 0 | 0 | 1 | 0 | 0 | 1 | 1 |
| 0 | 0 | 1 | 1 | 0 | 0 | 1 | 0 |
| 0 | 0 | 1 | 0 | 0 | 1 | 1 | 0 |
| 0 | 1 | 1 | 0 | 0 | 1 | 1 | 1 |
| 0 | 1 | 1 | 1 | 0 | 1 | 0 | 1 |
| 0 | 1 | 0 | 1 | 0 | 1 | 0 | 0 |
| 0 | 1 | 0 | 0 | 1 | 1 | 0 | 0 |
| 1 | 1 | 0 | 0 | 1 | 1 | 0 | 1 |
| 1 | 1 | 0 | 1 | 1 | 1 | 1 | 1 |
| 1 | 1 | 1 | 1 | 0 | 0 | 0 | 1 |

El siguiente paso consiste en minimizar las expresiones de las ecuaciones de los Dj utilizando Karnaugh. Usaremos comodines ("don't care") en las cuentas que no son

![](img/08_Contadores/n08-p006-fig-07.png){width=66%}

| Q Q / 3 2 Q Q 1 0 | 00 |   | 01 | 11 | 10 |   |
|---|---|---|---|---|---|---|
| 00 | X |   |   |   | X |   |
| 01 | 1 |   |   | 1 |   | X |
| 11 | 1 |   |   |   |   | X |
| 10 | 1 |   | 1 | X | X |   |

<!-- Nota 08, p. 7 -->

D0

![](img/08_Contadores/n08-p007-fig-08.png){width=51%}

![](img/08_Contadores/n08-p007-fig-09.png){width=20%}

Las ecuaciones resultantes son:

D~3~ = Q~1~'Q~0~' + Q~3~Q~1~' D~2~ = Q~0~' + Q~3~'Q~2~ + Q~2~Q~1~'

D~1~ = Q~2~' + Q~1~Q~0~' + Q~3~Q~1~'Q~0~D~0~ = Q~3~ + Q~2~'Q~1~' + Q~2~Q~1~

El circuito completo queda como se muestra en la siguiente figura.

Hay un detalle que todavía debemos resolver: ¿qué pasa cuando encendemos el circuito? No sabemos en qué estado inicial quedarán los flip-flops. Para solucionarlo debemos agregar una línea de reset, que permite llevar el circuito a un estado inicial conocido. La señal de reset debe conectarse a las entradas asíncronas de los flip-flops, de manera que pueda establecer este estado independientemente de la señal de reloj. En este caso, el reset llevará al circuito al estado 0111, desde donde comenzará la secuencia.

<!-- Nota 08, p. 8 -->

![](img/08_Contadores/n08-p008-fig-10.png){width=34%}

