# Partes III y IV: E/S e interrupciones desde cero (caps. 23 a 32)
parte('III', 'Entrada/salida', 'Cómo la CPU habla con los periféricos: las instrucciones IN y OUT, los buses, los registros de un controlador, las máscaras de bits y las tres formas de esperar a un periférico.')

# ---------- 23 ----------
cap(23, 'IN y OUT a fondo')
p('El 8086 tiene dos espacios de direcciones: la <b>memoria</b> (1 MB, se accede con MOV y casi todas las instrucciones) y el espacio de <b>E/S</b> (64 K puertos, solo con IN y OUT). Un <b>puerto</b> es la dirección de un registro de un controlador.')
raw(table(['Instrucción', 'Qué hace', 'Operandos permitidos', 'Banderas'], [
    ['<code>IN AL, DX</code>', 'Lee un byte del puerto cuyo número está en DX y lo deja en AL.', 'destino AL (byte) o AX (palabra); puerto en DX o inmediato de 8 bits (<code>IN AL, 60h</code>)', 'no cambia ninguna'],
    ['<code>IN AX, DX</code>', 'Lee una palabra (16 bits) del puerto DX.', 'igual', 'no cambia'],
    ['<code>OUT DX, AL</code>', 'Escribe el byte de AL en el puerto DX.', 'origen AL o AX; puerto en DX o inmediato de 8 bits', 'no cambia'],
    ['<code>OUT DX, AX</code>', 'Escribe la palabra AX en el puerto DX.', 'igual', 'no cambia'],
], 'small'))
raw(code('''
; Leer el puerto 60h (por ejemplo, el dato de un teclado)
MOV DX, 60h     ; DX = número de puerto (también vale: IN AL, 60h)
IN  AL, DX      ; AL = byte que entrega el controlador; DX no cambia

; Escribir 5 en el puerto 80h
MOV DX, 80h     ; DX = puerto destino
MOV AL, 5       ; AL = dato (OUT solo acepta AL o AX como dato)
OUT DX, AL      ; el controlador recibe 05h

; Palabra de 16 bits
IN  AX, DX      ; AL = byte del puerto DX, AH = byte del puerto DX+1
OUT DX, AX      ; escribe AL en DX y AH en DX+1 (puerto de 16 bits)
''', 'asm'))
traza(['Instrucción', 'DX', 'AL', 'Puerto 60h', 'Puerto 80h'], [
    ['(antes)', '0000', '00', '41h (dato listo)', '00'],
    ['MOV DX, 60h', '<b>0060</b>', '00', '41h', '00'],
    ['IN AL, DX', '0060', '<b>41</b>', '41h (si "se borra al leer", ahora 00)', '00'],
    ['MOV DX, 80h', '<b>0080</b>', '41', '—', '00'],
    ['MOV AL, 5', '0080', '<b>05</b>', '—', '00'],
    ['OUT DX, AL', '0080', '05', '—', '<b>05</b>'],
])
p('En C del curso: <code>x = in(0x60);</code> e <code>out(0x80, 5);</code> (cap. 9). Nunca se traducen con MOV a memoria.')
chunk(5)

# ---------- 24 ----------
cap(24, 'Buses y controladores')
chunk(2)
chunk(3)

# ---------- 25 ----------
cap(25, 'Máscaras de bits y precedencia de operadores')
p('Un registro de E/S agrupa varios datos en un byte: cada bit o grupo de bits significa otra cosa. Una <b>máscara</b> es un valor con 1 en los bits que interesan. Probá en la tabla de abajo: hacé clic en los bits del valor y de la máscara.')
widget('bits')
chunk(4)
raw(table(['Precedencia en C (de mayor a menor, lo que importa acá)', 'Ejemplo'], [
    ['<code>~</code>, <code>!</code> (unarios)', '<code>~0x02</code> = FDh en un byte'],
    ['<code>*</code> <code>/</code> <code>%</code>', ''],
    ['<code>+</code> <code>-</code>', ''],
    ['<code>&lt;&lt;</code> <code>&gt;&gt;</code>', '<code>1 &lt;&lt; k + 1</code> es <code>1 &lt;&lt; (k+1)</code>'],
    ['<code>&lt;</code> <code>&lt;=</code> <code>&gt;</code> <code>&gt;=</code>', ''],
    ['<code>==</code> <code>!=</code>', 'van <b>antes</b> que <code>&amp;</code>: por eso <code>x &amp; 1 == 1</code> está mal'],
    ['<code>&amp;</code>, luego <code>^</code>, luego <code>|</code>', ''],
    ['<code>&amp;&amp;</code>, luego <code>||</code>', ''],
    ['<code>=</code> <code>|=</code> <code>&amp;=</code>', 'lo último'],
], 'small'))
raw(box('ok', 'Regla práctica', '<p>Siempre que mezcles <code>&amp;</code> o <code>|</code> con una comparación, poné paréntesis: <code>if ((estado &amp; 0x01) != 0)</code>.</p>'))

# ---------- 26 ----------
cap(26, 'Sondeo, interrupciones y DMA sobre un mismo ejemplo')
p('Un teclado entrega un byte por tecla en el puerto 60h; el bit 0 del puerto 64h indica "hay dato". Tres formas de leerlo:')
raw(table(['Técnica', 'Código', 'Qué hace la CPU mientras no hay tecla'], [
    ['Sondeo (polling)', '<code>while (!(in(0x64) &amp; 1)); c = in(0x60);</code>', 'Gira en el while: no hace nada útil.'],
    ['Interrupción', '<code>void interrupt teclado(void) { c = in(0x60); }</code>', 'Ejecuta el programa; el hardware invoca la rutina cuando hay tecla.'],
    ['DMA', 'la CPU programa "mové 512 bytes del disco a la dirección X" y espera la interrupción de fin', 'Ejecuta otra cosa; el controlador DMA usa el bus para copiar.'],
], 'small'))
chunk(6)

# ---------- 26b ----------
cap('26b', 'DMA y coherencia de la caché (complementario)')
p('Esta sección sale de la Nota 19 (19.6.7), que es oficial, y de los resúmenes de estudiantes de la carpeta de Drive, que sirven solo como apoyo. El DMA copia entre un controlador y la memoria principal sin pasar por la CPU, y por eso la caché puede quedar con una copia vieja.')
raw(table(['Política de la CPU', 'DMA lee de memoria', 'DMA escribe en memoria'], [
    ['Write-through', 'Sin problema: la memoria siempre está al día.', 'La caché queda vieja: se <b>invalida</b> la línea y el próximo acceso de la CPU es un miss.'],
    ['Write-back', 'La memoria puede estar vieja: se <b>frena al DMA</b>, se copia la línea de la caché a memoria y recién entonces sigue.', 'Se <b>invalida</b> la línea de la caché, igual que en write-through.'],
], 'small'))
p('La técnica con la que el controlador de caché mira el bus de memoria para detectar esos accesos del DMA se llama <b>bus snooping</b>. En un sistema con varios procesadores que comparten memoria pasa lo mismo.')
raw(box('warn', 'Ojo con un resumen de estudiante', '<p>El resumen sin año de preguntas del segundo parcial dice que, ante una escritura del DMA, la línea se marca con un <code>dirty bit</code>. La Nota 19 dice que la línea se <b>invalida</b> (bit de validez): dirty se usa en write-back para indicar que la línea fue modificada por la CPU y falta copiarla a memoria. No mezclar los dos.</p>'))
chunk(6)

# =====================================================================
parte('IV', 'Interrupciones desde cero', 'Qué es una interrupción, quién la pide, cómo se identifica, cómo se habilita y enmascara, y qué hace exactamente la CPU cuando la atiende.')

# ---------- 27 ----------
cap(27, 'Qué es una interrupción')
raw(table(['Sin interrupciones', 'Con interrupciones'], [
    ['El programa pregunta cada tanto "¿pasó algo?" (sondeo).', 'El periférico avisa; la CPU deja lo que hace, ejecuta una rutina y vuelve exactamente donde estaba.'],
    ['El programa decide cuándo mirar.', 'El hardware decide cuándo: entre dos instrucciones cualesquiera.'],
]))
p('Analogía: estás estudiando y suena el timbre. Marcás la página (guardar el contexto), atendés la puerta (rutina de servicio) y volvés a la página marcada (retorno). Lo que no podés hacer es volver con el libro en otra página: el programa interrumpido no se entera de que pasó algo.')
chunk(7)

# ---------- 28 ----------
cap(28, 'IRQ, INT e INTA: las señales')
raw(table(['Señal', 'Quién la pone', 'Significado'], [
    ['<b>IRQ</b> (interrupt request)', 'cada controlador de E/S, hacia el 8259', '"tengo un pedido". IRQ0…IRQ7 en un 8259'],
    ['<b>INT</b> (o INTR en el 8086)', 'el 8259 (o el OR de los controladores), hacia la CPU', 'hay al menos un pedido pendiente'],
    ['<b>INTA</b> (interrupt acknowledge)', 'la CPU, hacia el 8259', '"te atiendo: decime quién es"'],
    ['<b>identificador / tipo n</b>', 'el 8259, por el bus de datos', 'número de 8 bits (0…255) que elige la entrada del vector'],
    ['<b>NMI</b>', 'hardware crítico, directo a la CPU', 'pedido no enmascarable (tipo 2)'],
], 'small'))
raw(box('note', 'Qué significa INT(R) = 1', '<p>Que hay un pedido pendiente en la entrada de la CPU. No significa que se vaya a atender ya: la CPU lo atiende al terminar la instrucción en curso <b>y solo si IF = 1</b>. Si IF = 0, el pedido espera (por nivel) o queda guardado en el FF (por flanco).</p>'))
widget('ciclo')


# ---------- 28b ----------
cap('28b', 'El 8259: el controlador de interrupciones, desde cero')
p('Hasta acá aparecieron los nombres IRQ, INT e INTA y el "8259". Este capítulo explica qué es esa pieza, con un ejemplo que podés mover.')
h3('El problema que resuelve')
p('El 8086 tiene <b>una sola</b> entrada de pedido de interrupción (INTR). Pero una computadora tiene muchos periféricos que pueden necesitar atención: teclado, temporizador, disco, red… Hace falta una pieza que reciba todos esos pedidos y le hable a la CPU con una sola línea. Esa pieza es el <b>8259</b> (nombre del chip de Intel: <i>Programmable Interrupt Controller</i>, "controlador programable de interrupciones"). Pensalo como la <b>recepcionista</b> de un consultorio: los pacientes (periféricos) llegan por distintas puertas (IRQ0 a IRQ7), ella decide a quién hace pasar primero y le avisa al médico (la CPU).')
raw(table(['Qué hace el 8259', 'Cómo lo hace', 'Ejemplo'], [
    ['<b>Recibe</b> pedidos', '8 entradas, IRQ0 a IRQ7. Cada periférico se conecta a una.', 'el teclado en IRQ1, el timer en IRQ0'],
    ['<b>Ignora</b> los que se le pide (máscara)', 'Un bit por línea: si está en 1, ese pedido no llega a la CPU. Es la "deshabilitación" de la Nota 16, pero hecha en el controlador.', 'enmascarar el disco mientras se hace algo delicado'],
    ['<b>Ordena</b> por prioridad', 'IRQ0 es la más prioritaria, IRQ7 la menos. Si piden dos a la vez, pasa la de menor número.', 'timer y teclado juntos: gana el timer'],
    ['<b>Avisa</b> a la CPU', 'Pone en 1 su salida INT, conectada a INTR del 8086.', 'INT = 1'],
    ['<b>Identifica</b> a quién atender', 'Cuando la CPU responde con INTA, el 8259 pone en el bus de datos el <b>tipo</b> (número de 8 bits) = <b>base + número de IRQ</b>. La base la fija el software al arrancar.', 'base 08h: IRQ0 → tipo 8; IRQ1 → tipo 9'],
    ['<b>Evita interrupciones de menor prioridad</b>', 'Mientras una IRQ se está atendiendo, bloquea las de igual o menor prioridad.', 'el registro ISR (cap. 43)'],
], 'small'))
raw(box('key', 'Por qué el timer es el tipo 8 y el teclado el 9', '<p>En la PC clásica la base del 8259 es 08h. IRQ0 (timer) da el tipo 08h + 0 = 8 y IRQ1 (teclado) da 08h + 1 = 9. Por eso los problemas del curso usan el tipo 8 para el timer (examen 11/02/2026) y el 9 en el Práctico 10: no es un número al azar, es "base + línea".</p>'))
h3('Sus tres registros internos')
raw(table(['Registro', 'Qué guarda', 'Quién lo escribe', 'Fuente'], [
    ['<b>IRR</b> (Interrupt Request Register)', 'Un bit por IRQ: 1 = ese periférico está pidiendo.', 'el periférico, al levantar su línea', 'Hoja de datos del 8259A (complemento)'],
    ['<b>IMR</b> (Interrupt Mask Register)', 'Un bit por IRQ: 1 = ignorar ese pedido.', 'el software, con un OUT al puerto del 8259', 'Hoja de datos del 8259A (complemento)'],
    ['<b>ISR</b> (In-Service Register)', 'Un bit por IRQ: 1 = su rutina se está ejecutando.', 'el 8259, al recibir INTA; lo baja el software con EOI', 'Nota 16 (§ interrupción de interrupción)'],
], 'small'))
raw(box('note', 'Qué es oficial y qué es complemento', '<p>La Nota 16 nombra al 8259, su identificador de 8 bits por INTA y el registro ISR. Los nombres IRR e IMR y el detalle de cómo se programa (palabras ICW y OCW) vienen de la hoja de datos de Intel y se incluyen para entender el funcionamiento; no hace falta memorizarlos para el examen.</p>'))
h3('Pruébalo: un 8259 que podés mover')
p('Seguí este recorrido: (1) pedí atención en dos o tres IRQ haciendo clic en la fila <b>IRR</b>; (2) mirá cuál gana y qué tipo y entrada del vector le corresponden; (3) apretá <b>La CPU atiende</b> y mirá cómo ISR bloquea a las IRQ de menor prioridad; (4) enmascará alguna en <b>IMR</b>; (5) apretá <b>EOI + IRET</b> para terminar. Probá también destildar IF.')
widget('pic')
h3('Dos 8259 en cascada')
p('Con 8 líneas no alcanza en una PC con más periféricos. Se conecta la salida INT de un segundo 8259 ("esclavo") a la entrada IRQ2 del primero ("maestro"): quedan 7 + 8 = 15 líneas. Es la idea de la "cascada" (daisy chaining de controladores) que aparece en la solución oficial del problema de diseñar un controlador con 6 fuentes (19/12/2019, cap. 57).')
h3('Qué decir si te preguntan "qué es el 8259" en el examen')
raw(box('key', 'Respuesta corta', '<p>Es el controlador de interrupciones de la familia Intel: recibe los pedidos de varios periféricos (IRQ0 a IRQ7), permite enmascararlos, los ordena por prioridad, activa la entrada INTR de la CPU y, cuando la CPU responde con INTA, entrega por el bus de datos el identificador de 8 bits (tipo) de la interrupción, que la CPU usa como índice en el vector. Con el registro ISR recuerda qué interrupción se está atendiendo para no ser interrumpida por una de menor prioridad.</p>'))

# ---------- 29 ----------
cap(29, 'Enmascarar y deshabilitar: expresiones lógicas')
p('Hay dos llaves en serie. Una está en el controlador (<b>MASK_INT</b>, por periférico) y otra en la CPU (<b>IF</b>, para todos). Para que la rutina se invoque tienen que estar las dos cerradas.')
raw('<div class="formula">INT<sub>controlador</sub> = ESTADO.INT AND MASK_INT &nbsp;&nbsp;&nbsp; atiende = INT<sub>controlador</sub> AND IF</div>')
raw(table(['ESTADO.INT', 'MASK_INT', 'IF', 'INT del controlador', '¿Se invoca la rutina?'], [
    ['0', 'x', 'x', '0', 'no: no hay pedido'],
    ['1', '0', 'x', '0', 'no: controlador deshabilitado (el bit de ESTADO igual se ve en 1 por sondeo)'],
    ['1', '1', '0', '1', 'no todavía: enmascarado; queda pendiente'],
    ['1', '1', '1', '1', '<b>sí</b>, al final de la instrucción en curso'],
], 'small'))
widget('mask')
chunk(10)

# ---------- 30 ----------
cap(30, 'CLI y STI')
raw(table(['Instrucción', 'Efecto', 'En C del curso', 'Afecta a NMI'], [
    ['<code>CLI</code>', 'IF = 0: la CPU ignora INTR', '<code>disable()</code>', 'no'],
    ['<code>STI</code>', 'IF = 1: la CPU vuelve a atender INTR', '<code>enable()</code>', 'no'],
], 'small'))
p('Se usan para proteger una <b>sección crítica</b>: un tramo que no puede quedar a medias si llega una interrupción. Ejemplo: escribir las dos palabras de una entrada del vector (si llega la interrupción con IP nuevo y CS viejo, salta a cualquier lado), o leer una variable de 32 bits que la rutina modifica.')
raw(code('''
CLI                              ; nadie interrumpe desde acá
MOV WORD PTR ES:[24h], OFFSET r  ; IP de la rutina
MOV WORD PTR ES:[26h], SEG r     ; CS de la rutina
STI                              ; vuelven las interrupciones
''', 'asm'))
p('Problema: <code>STI</code> pone IF = 1 <b>siempre</b>, aunque antes estuviera en 0. Si este código lo llama alguien que tenía las interrupciones deshabilitadas a propósito, se las habilitás sin querer. Miralo en el simulador:')
widget('stack', esc='clisti')

# ---------- 31 ----------
cap(31, 'PUSHF / CLI / POPF: guardar y restaurar IF')
raw(table(['Instrucción', 'Pila', 'IF'], [
    ['<code>PUSHF</code>', 'SP = SP − 2; [SS:SP] = FLAGS (incluye el IF actual)', 'no cambia'],
    ['<code>CLI</code>', '—', '0'],
    ['(sección crítica)', '—', '0'],
    ['<code>POPF</code>', 'FLAGS = [SS:SP]; SP = SP + 2', '<b>vuelve al valor que tenía</b>'],
], 'small'))
widget('stack', esc='pushfcli')
raw(box('note', 'Cuál usar en el examen', '<p>Las soluciones oficiales instalan con <code>CLI</code> … <code>STI</code> en el <code>main</code> (al arrancar, cuando se sabe que conviene habilitar). <code>PUSHF/CLI/POPF</code> es lo correcto cuando no sabés en qué estado estaba IF; en una máquina no dedicada es la forma prolija.</p>'))

# ---------- 32 ----------
cap(32, 'Identificación, prioridades y el ciclo completo en el 8086')
chunk(9)
chunk(11)
