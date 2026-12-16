## Cómo usar este banco

**Cómo se aprueba el examen.** El examen tiene 4 preguntas y 2 problemas, dura 3 horas y no se puede usar material ni calculadora. Para aprobar hay que contestar bien **dos de las cuatro preguntas** y **uno de los dos problemas, completo de principio a fin**. Este banco está armado con esa regla: la Parte 1 entrena las preguntas y la Parte 2 los problemas.

**Qué es pregunta y qué es problema.** Se respeta la división de cada examen:
- **Preguntas teóricas (Parte 1):** las 4 preguntas del comienzo de cada examen, todas, también las que son ejercicios prácticos chicos (Karnaugh, conversiones, construir una ROM o un flip-flop, un trozo de assembler, interpretar una dirección para la caché).
- **Problemas (Parte 2):** los 2 ejercicios largos del final de cada examen.
- Casos especiales: los exámenes de febrero, marzo y julio de 2021 y el del 19/02/2014 tuvieron solo problemas, y van enteros a la Parte 2. El de febrero de 2021 fue en línea con 6 ejercicios: los ejercicios 1 y 3 (cortos) van como preguntas y los otros 4 como problemas. El simulacro de 2021 no se incluye.

**Cómo está ordenado.** Cada parte se divide en dos:
- **Desde diciembre de 2024** (NUM_TA preguntas y NUM_PA problemas): los 6 exámenes más recientes, con el equipo docente y el estilo de letra actuales. Conviene empezar por acá.
- **Exámenes anteriores** (diciembre de 2011 a julio de 2024).

Dentro de cada mitad, las preguntas y los problemas se agrupan por tema, del examen más nuevo al más viejo. En total: NUM_T preguntas y NUM_P problemas de NUM_EX exámenes.

**De dónde salen las respuestas.**
- **Solución oficial:** la que publicó la cátedra junto con la letra (`Material_Curso/Pruebas_anteriores/`). Todos los exámenes del catálogo tienen solución oficial; el texto y las figuras (circuitos, tablas, diagramas de estados, mapas de Karnaugh) se copian tal cual del PDF de la cátedra, sin cambiar el contenido.
- **Redactada en limpio:** para las preguntas que ya estaban en el banco anterior, la solución oficial pasada en limpio, con las erratas corregidas. Si la solución oficial tenía una figura, se agrega abajo.
- **Recuadros ocres (Nota, Errata, Cómo encararlo):** agregados propios a partir de las Notas del curso: errores conocidos de la solución oficial, pasos que la solución da por sabidos o una guía del método.
- La cátedra aclara que sus soluciones teóricas son "las mínimas aceptables": en el examen conviene justificar un poco más.

**Cómo practicar los problemas.** Leé la letra (recuadro de color), tapá la solución y resolvelo entero en papel con tiempo (una hora por problema). Recién después compará. En el examen un problema vale solo si está completo y correcto, así que practicá hasta el final, incluidas la tabla de verdad, la minimización y el circuito, o el assembler con la preservación de registros.

## Las cuatro recetas de los problemas

El método general de cada familia de problemas. Volvé acá cuando no sepas por dónde empezar.

**Receta A: problemas de ROM.**

1. **Entradas y salidas.** Las entradas de la ROM son **todos** los datos de los que depende la respuesta, uno detrás del otro: esa concatenación es la **dirección**. La salida es la respuesta, con los bits justos para su rango (de 0 a 16 hacen falta 5 bits, porque 2^4 = 16 no alcanza para 17 valores).
2. **Organización y tamaño.** Con n bits de entrada y m de salida, la ROM es de **2^n × m** (2^n palabras de m bits). Capacidad = 2^n · m bits.
3. **Construir con ROMs más chicas.** Hay tres movimientos, y casi siempre se combinan:
   - **Más bits por palabra:** varias ROMs **en paralelo**, con las mismas direcciones; cada una aporta una parte de la salida.
   - **Más palabras:** los bits altos de la dirección eligen qué ROM responde, con un **decodificador** a las entradas **CS** (chip select); las salidas se juntan con un **OR** (con CS = 0 una ROM da todos ceros) o con salidas en tercer estado (OE).
   - **Una ROM ancha usada como varias angostas:** si la ROM tiene k veces más bits de los que hace falta, cada palabra guarda k palabras chicas, y los bits altos de la dirección eligen cuál con **multiplexores**.
4. **Programa de carga en C.** Un `for` por cada dato de entrada (o uno solo sobre todas las direcciones), calcular la respuesta y guardarla en `ROM[dirección]`. La dirección se arma igual que en el paso 1, con desplazamientos (`<<`) y OR (`|`).

**Receta B: E/S con interrupciones en C.**

1. **Inventario de E/S.** Una tabla con cada puerto: nombre, lectura o escritura, tamaño, qué significa cada bit y si se borra al leerlo. Otra con cada interrupción: rutina, cuándo ocurre y, si se va a compilar, su número.
2. **¿Dedicada o no?** Si la máquina es **dedicada**, `main` termina en un `while (1)` que puede hacer trabajo. Si **no es dedicada**, toda la lógica va en las rutinas de interrupción y `main` instala y retorna.
3. **Estados.** Dibujar los estados (por ejemplo LIBRE, COBRANDO, ENTREGA) y, para cada interrupción, qué hace en cada estado. Los eventos que la letra manda ignorar también son transiciones: se quedan en el mismo estado.
4. **Tiempo.** Cada plazo se cuenta en tics del timer: tics = plazo × frecuencia (20 ms a 1 kHz son 20 tics; 5 min a 1 Hz son 300). El contador se **reinicia** en el evento desde el que se mide el plazo, y se **satura** para que no desborde.
5. **Variables globales** con el tipo más chico que alcance (`unsigned char`, `unsigned short`, `unsigned long` si pasa de 65535).
6. **`main`:** `disable()`, instalar las rutinas, poner las salidas en un estado conocido (apagar todo), `enable()`.
7. **Rutinas:** leer cada puerto **una sola vez** en una variable local (muchos se borran al leerlos), usar máscaras para los bits, decidir según el estado y escribir las salidas con `out`.
8. **Repasar contra la letra:** cada frase de la letra tiene que quedar resuelta en algún lugar del código. Revisar casos borde: un evento en un estado inesperado, un contador justo en el límite, un valor 0.

**Receta C: compilar a 8086 con stack.**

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

**El error más común:** usar BP para otra cosa dentro del procedimiento. Desde que BP cambia, `[BP+4]` ya no es el parámetro, y el final del procedimiento (que lee `[BP+2]` o hace `POP BP`) se rompe. La solución oficial de julio de 2026 tiene exactamente este error.

**Receta D: circuito secuencial (máquina de estados).**
1. **Entradas y salidas.** Listar las señales de entrada y de salida con su significado (qué vale 1).
2. **Diagrama de estados.** Decidir si es Moore (salidas según el estado) o Mealy (salidas según estado y entrada). Dibujar el diagrama: desde cada estado, una flecha para cada combinación de entradas. Verificar que no falte ningún caso.
3. **Codificar los estados.** Con k estados hacen falta ⌈log2 k⌉ flip-flops. Elegir una codificación (en general, binaria en orden).
4. **Tabla de transiciones.** Una fila por estado actual y entrada: estado siguiente y salidas.
5. **Tabla de excitación.** Para flip-flops D, la entrada D es el bit del estado siguiente. Para JK o T, usar la tabla de excitación del flip-flop (por ejemplo JK: 0→0 es J=0, K=X; 0→1 es J=1, K=X; 1→0 es J=X, K=1; 1→1 es J=X, K=0).
6. **Minimizar** cada entrada de flip-flop y cada salida con Karnaugh, aprovechando los estados no usados como indiferencias.
7. **Dibujar el circuito:** flip-flops con el mismo reloj, la lógica combinatoria de las entradas y la de las salidas, y el reset al estado inicial si la letra lo pide.

## Qué tipo de problema toca

Los problemas de los exámenes caen casi siempre en cuatro familias. En cada examen suele haber uno de assembler 8086 (con o sin E/S) y uno de circuitos (ROM o secuencial):

| Familia | Qué se pide | Dónde está en la Parte 2 |
|---|---|---|
| Sistema dedicado con 8086 | Programa en C o assembler con E/S por puertos, interrupciones y timer | Sistemas con 8086: E/S e interrupciones |
| Programación en 8086 | Compilar una función de C (muchas veces recursiva, sobre árboles o listas), pasaje por stack, consumo de stack | Programación en 8086 |
| ROM | Entradas, salidas, organización y tamaño; construirla con las ROM dadas; programa en C que la carga | Memorias ROM |
| Circuito secuencial | Diagrama de estados, codificación, tabla de transiciones, Karnaugh y circuito con flip-flops | Circuitos secuenciales |
