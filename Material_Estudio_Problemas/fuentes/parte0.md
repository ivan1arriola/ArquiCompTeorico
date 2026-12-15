# Cómo usar este documento

**Qué hay.** Los 6 problemas de los tres últimos exámenes del curso, resueltos paso a paso:

| Examen | Problema | Tipo | Qué hay que hacer |
|---|---|---|---|
| 15/12/2025 | 1 | Memorias ROM | Diseñar y construir una ROM y escribir su carga en C |
| 15/12/2025 | 2 | E/S con interrupciones | Programar en C un controlador (velocidad crucero) |
| 11/02/2026 | 1 | E/S con interrupciones | Programar en C un receptor y compilarlo a 8086 |
| 11/02/2026 | 2 | 8086 con stack | Compilar una función recursiva y calcular el consumo de stack |
| 23/07/2026 | 1 | E/S con interrupciones | Programar en C una máquina expendedora |
| 23/07/2026 | 2 | 8086 con stack | Ubicar un struct en memoria, compilar una función y calcular un límite |

Para aprobar el examen alcanza con **un problema entero bien resuelto** más dos preguntas. Los problemas son siempre de pocos tipos, y estos tres exámenes cubren los tres más frecuentes de los últimos años: **ROM**, **E/S con interrupciones** y **compilar a 8086 con stack**. Si dominás uno de esos tipos, tenés muchas chances de encontrarlo en el examen.

**Cómo está armado cada problema.**
1. **Consigna**, copiada de la letra oficial.
2. **Qué hay que saber**: lo mínimo de teoría para encararlo.
3. **Paso a paso**: cómo se llega a la solución, en el orden en que conviene pensarla en el examen.
4. **Solución completa**, con un comentario en cada línea de código.
5. **Errores de la solución oficial**: varias soluciones publicadas tienen errores, y es mejor no copiarlos.
6. **Para otros problemas**: qué parte del razonamiento se repite.

**Qué se verificó.**
- Todo el código C se compiló con gcc y se probó con simulaciones de los eventos (pulsos del timer, bytes que llegan, monedas, etc.).
- Todo el código 8086 se ensambló con NASM y se **ejecutó en un emulador de x86 en modo real** (Unicorn), con cientos de casos al azar comparados contra el resultado esperado. Las mismas pruebas se corrieron sobre las soluciones oficiales: así se confirmaron sus errores.
- Las pruebas están en `Proyecto/Verificaciones/Problemas_ultimos_3_examenes/`.

# Las tres recetas

Antes de los problemas, el método general de cada tipo. Volvé acá cuando no sepas por dónde empezar.

## Receta A: problemas de ROM

1. **Entradas y salidas.** Las entradas de la ROM son **todos** los datos de los que depende la respuesta, uno detrás del otro: esa concatenación es la **dirección**. La salida es la respuesta, con los bits justos para su rango (de 0 a 16 hacen falta 5 bits, porque 2^4 = 16 no alcanza para 17 valores).
2. **Organización y tamaño.** Con n bits de entrada y m de salida, la ROM es de **2^n × m** (2^n palabras de m bits). Capacidad = 2^n · m bits.
3. **Construir con ROMs más chicas.** Hay tres movimientos, y casi siempre se combinan:
   - **Más bits por palabra:** varias ROMs **en paralelo**, con las mismas direcciones; cada una aporta una parte de la salida.
   - **Más palabras:** los bits altos de la dirección eligen qué ROM responde, con un **decodificador** a las entradas **CS** (chip select); las salidas se juntan con un **OR** (con CS = 0 una ROM da todos ceros) o con salidas en tercer estado (OE).
   - **Una ROM ancha usada como varias angostas:** si la ROM tiene k veces más bits de los que hace falta, cada palabra guarda k palabras chicas, y los bits altos de la dirección eligen cuál con **multiplexores**.
4. **Programa de carga en C.** Un `for` por cada dato de entrada (o uno solo sobre todas las direcciones), calcular la respuesta y guardarla en `ROM[dirección]`. La dirección se arma igual que en el paso 1, con desplazamientos (`<<`) y OR (`|`).

## Receta B: E/S con interrupciones en C

1. **Inventario de E/S.** Una tabla con cada puerto: nombre, lectura o escritura, tamaño, qué significa cada bit y si se borra al leerlo. Otra con cada interrupción: rutina, cuándo ocurre y, si se va a compilar, su número.
2. **¿Dedicada o no?** Si la máquina es **dedicada**, `main` termina en un `while (1)` que puede hacer trabajo. Si **no es dedicada**, toda la lógica va en las rutinas de interrupción y `main` instala y retorna.
3. **Estados.** Dibujar los estados (por ejemplo LIBRE, COBRANDO, ENTREGA) y, para cada interrupción, qué hace en cada estado. Los eventos que la letra manda ignorar también son transiciones: se quedan en el mismo estado.
4. **Tiempo.** Cada plazo se cuenta en tics del timer: tics = plazo × frecuencia (20 ms a 1 kHz son 20 tics; 5 min a 1 Hz son 300). El contador se **reinicia** en el evento desde el que se mide el plazo, y se **satura** para que no desborde.
5. **Variables globales** con el tipo más chico que alcance (`unsigned char`, `unsigned short`, `unsigned long` si pasa de 65535).
6. **`main`:** `disable()`, instalar las rutinas, poner las salidas en un estado conocido (apagar todo), `enable()`.
7. **Rutinas:** leer cada puerto **una sola vez** en una variable local (muchos se borran al leerlos), usar máscaras para los bits, decidir según el estado y escribir las salidas con `out`.
8. **Repasar contra la letra:** cada frase de la letra tiene que quedar resuelta en algún lugar del código. Revisar casos borde: un evento en un estado inesperado, un contador justo en el límite, un valor 0.

## Receta C: compilar a 8086 con stack

1. **Mapa de memoria de los structs.** Escribir el desplazamiento de cada campo: `char` 1 byte, `short` y punteros 2 bytes, sin relleno. Un arreglo de structs es uno detrás del otro.
2. **Marco del procedimiento.** Al entrar: `PUSH BP` y `MOV BP, SP`. Desde ahí:

| Dirección | Contenido |
|---|---|
| [BP+0] | BP del llamador |
| [BP+2] | IP de retorno (llamado NEAR) |
| [BP+4] | último parámetro apilado |
| [BP+6] | penúltimo parámetro apilado, y así |

3. **Salvar registros:** `PUSH` de cada registro que se modifica (si la letra pide preservarlos) y `POP` en orden inverso antes de volver.
4. **Resultado por stack:** se escribe sobre el lugar del parámetro, `MOV [BP+4], AX`, y el llamador lo saca con `POP`.
5. **Retirar parámetros:** si lo pide la letra, como `RET n` **no está permitido** (la cartilla solo tiene `RET`), antes de restaurar se copia el IP de retorno sobre el parámetro más profundo (`MOV BX, [BP+2]` / `MOV [BP+2+2k], BX`, con k parámetros), y al final `POP BP`, `ADD SP, 2k` y `RET`. Si no lo pide, los saca el llamador.
6. **Traducir el C:** `if` y `while` con `CMP` y saltos (`JE`/`JNE`; `JB`/`JA` sin signo; `JL`/`JG` con signo); `a->campo` es `ES:[BX+desplazamiento]` si los punteros son relativos a ES; `p = p->sig` es `MOV BX, ES:[BX+desp_sig]`.
7. **Consumo de stack:** por llamado se suman parámetros, IP de retorno, BP y registros salvados. El máximo es (bytes por llamado) × (profundidad máxima de llamados anidados).

::: ojo
**El error más común:** usar BP para otra cosa dentro del procedimiento. Desde que BP cambia, `[BP+4]` ya no es el parámetro, y el final del procedimiento (que lee `[BP+2]` o hace `POP BP`) se rompe. La solución oficial de julio de 2026 tiene exactamente este error.
:::
