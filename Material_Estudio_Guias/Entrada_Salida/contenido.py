# Contenido de la guía (se ejecuta dentro de gen.py).

# ---------- Portada ----------
raw('''<div class="cover">
<div class="kick">ARQUITECTURA DE COMPUTADORAS · FING · UDELAR</div>
<h1>Entrada/salida e interrupciones</h1>
<div class="sub">En C y en 8086. Guía corregida: primero el diagrama o la tabla, después la explicación</div>
<p class="cv">Versión revisada de la guía integral de E/S e interrupciones. Se contrastó con las Notas de Teórico 15 (v4.4, 2026) y 16 (2026), el Práctico 9, el Taller 9, el Práctico 10 y el Taller 10 (2026), OpenFING 2022 (clases 16 a 18), las soluciones oficiales de exámenes y parciales y el <i>Banco de preguntas y problemas de exámenes</i> (versión del 14/12/2026): las 8 preguntas de E/S, los 5 problemas desde diciembre de 2024 y el catálogo de los 31 anteriores.</p>
''')
raw(table(['Qué se corrigió o agregó respecto a la versión anterior', 'Dónde'], [
    ['<b>Bomba de agua (Práctico 9, ej. 2):</b> la versión anterior inventaba una interrupción. En la letra no hay ninguna: se hace sondeo del bit 0 de BOMBA con lectura, modificación y escritura.', '§22'],
    ['<b>OR cableado con detección por flanco:</b> "atender todos los pendientes y salir" no alcanza (Nota 16). La rutina repite el recorrido hasta una pasada completa sin pedidos.', '§8'],
    ['<b>Tipos de registro de la Nota 15:</b> se agregan "solo escritura (leer da cualquier cosa)" y "lectura/escritura independiente".', '§3'],
    ['<b>Banco:</b> son 8 preguntas, no 6. Se agrega la del 21/02/2022 (cargar el vector desde E/S en 8086).', '§32'],
    ['<b>Problemas nuevos:</b> balanza del 23/07/2025 (máquina <b>no dedicada</b>) y cartel de LEDs del 13/02/2025, con las erratas de sus soluciones oficiales.', '§28, §29'],
    ['<b>Teoría de las Notas que faltaba:</b> buses, deshabilitación por controlador (MASK_INT), prioridades, interrupción de interrupción, sondeo dentro de un sistema con interrupciones, circuito de la entrada INT.', '§2, §6, §8, §10'],
    ['<b>Controlador de interrupciones en hardware</b> (20/02/2020 y 19/12/2019) y <b>catálogo de los 31 problemas anteriores</b> del banco.', '§31, §33'],
], 'small'))
raw('</div>')
brk()

# ---------- 1 ----------
sec(1, 'Mapa de la guía')
raw(table(['Bloque', 'Qué tenés que poder hacer', 'Secciones'], [
    ['Hardware de E/S', 'Buses, controlador, registros y sus tipos de acceso; E/S aislada o mapeada.', '2–5'],
    ['Mecanismo', 'Sondeo, interrupción y DMA; nivel y flanco; identificación; habilitación y prioridades.', '6–10'],
    ['8086', 'Ciclo de atención, vector, instalación, stack e IRET, variables con CS:.', '11–15'],
    ['Programar', 'Dedicada o no, C del curso, receta, tiempos y compilación a 8086.', '16–21'],
    ['Ejercicios', 'Prácticos 9 y 10, Taller 9 y los 5 problemas del banco desde diciembre de 2024, más el DMA del parcial 2025.', '22–30'],
    ['Examen', 'Controlador en hardware, las 8 preguntas del banco, catálogo de problemas anteriores y lista de control.', '31–34'],
]))
raw(table(['Fuente', 'Rol en esta guía'], [
    ['Notas de Teórico 15 (E/S, v4.4, 2026) y 16 (Interrupciones, 2026)', 'Autoridad. Si algo difiere, manda la Nota.'],
    ['Soluciones oficiales (exámenes, parcial 2025, banco)', 'Qué se espera en la respuesta. Sus erratas se marcan.'],
    ['Prácticos 9 y 10, talleres 9 y 10, presentación del Práctico 9 (2026)', 'Letras de los ejercicios y criterio del curso (dedicada / no dedicada).'],
    ['OpenFING 2022, clases 16 a 18', 'Explicación oral.'],
    ['Intel 8086 Family User\'s Manual', 'Complemento: orden real de los pasos, TF.'],
], 'small'))
raw(box('key', 'Cómo se aprueba', '<p>El examen tiene 4 preguntas y 2 problemas (3 horas, sin material ni calculadora). Para aprobar hay que contestar bien 2 preguntas y 1 problema <b>completo</b>. El problema de E/S con interrupciones aparece en casi todos los exámenes: es el que más conviene dominar.</p>'))

# ---------- 2 ----------
sec(2, 'Buses: cómo se conectan CPU, memoria y E/S')
raw(svg_bus())
raw(table(['Clasificación (Nota 15)', 'Tipos', 'Idea'], [
    ['Por las líneas', 'Direcciones · datos · control', 'Qué posición se accede · qué valor viaja · cómo y cuándo (Memory/IO Read/Write, Bus_Request/Grant, Transfer_ACK, Interrupt_Request/ACK, Clock, Reset).'],
    ['Por complejidad', '<b>Simple</b> (maestro-esclavo)', 'Un solo maestro (la CPU) inicia y controla toda transferencia; los esclavos esperan (por sondeo o avisando con una interrupción).'],
    ['', '<b>Inteligente</b> (bus mastering)', 'Cualquiera puede ser maestro; un arbitraje decide. <b>Centralizado = jerárquico</b> (bus request / bus grant a un árbitro). <b>Distribuido = equitativo</b> (sin árbitro, "votación").'],
    ['Por ubicación', 'Internos · externos', 'Interno: dentro de la frontera del sistema (bus de memoria). Externo: SCSI, USB.'],
    ['De expansión', 'ISA, MCA, EISA, VLB, PCI, AGP, PCIe', 'Conectan tarjetas a la placa madre. PCIe es serie, con "lanes" x1…x16, y full-duplex.'],
], 'small'))
p('Lo que caracteriza un bus: especificación mecánica (conectores), eléctrica (voltajes, ancho de direcciones y datos, tiempos, reloj) y el <b>protocolo de comunicaciones</b>. El ancho de datos, si direcciones y datos van multiplexados y la frecuencia del reloj fijan la tasa de transferencia.')

# ---------- 3 ----------
sec(3, 'Controlador de E/S y sus registros')
raw(svg_controlador())
raw(table(['Tipo de registro (Nota 15)', 'Qué pasa', 'Consecuencia al programar'], [
    ['Solo lectura', 'Si se escribe, no tiene efecto.', 'Solo <code>in()</code>.'],
    ['Solo escritura', 'Si se lee, el resultado es <b>impredecible</b>.', 'Guardar una copia en una variable o armar el byte completo cada vez.'],
    ['Lectura/escritura <b>independiente</b>', 'Dos registros distintos en la misma dirección: uno de lectura y otro de escritura.', 'Lo que escribís <b>no</b> se puede releer: no sirve leer-modificar-escribir.'],
    ['Lectura/escritura normal', 'Se comporta como memoria.', 'Para tocar un bit: leer, aplicar máscara y escribir.'],
    ['"Se borra al leer" (dato de la letra)', 'La lectura consume el dato.', 'Leer <b>una sola vez</b> por evento y guardar en una variable.'],
], 'small'))
p('Registros típicos: <b>datos de entrada</b>, <b>datos de salida</b>, <b>estado</b> (dato disponible, salida libre, pedido de interrupción pendiente, error) y <b>control</b> (órdenes, modo, máscara de interrupción). Los bits no definidos pueden valer cualquier cosa: para comparar hay que <b>enmascarar</b>, y al escribir algunos bits reservados deben ir en un valor fijo.')
raw(box('warn', 'La regla que más se olvida', '<p>"Lectura/escritura" en una letra de examen significa lectura/escritura normal salvo que diga lo contrario. Si dice solo escritura, no hay lectura posible: llevá una copia en una variable (<code>copia = copia | 0x01; out(P, copia);</code>).</p>'))

# ---------- 4 ----------
sec(4, 'Máscaras: tocar un bit sin romper los demás')
raw(table(['Operación', 'C', '8086 (byte en AL)'], [
    ['¿Está en 1 el bit k?', '<code>(x &amp; (1 &lt;&lt; k)) != 0</code>', '<code>TEST AL, máscara</code> + <code>JNZ</code>'],
    ['Poner en 1 el bit k', '<code>x = x | (1 &lt;&lt; k)</code>', '<code>OR AL, máscara</code>'],
    ['Poner en 0 el bit k', '<code>x = x &amp; ~(1 &lt;&lt; k)</code>', '<code>AND AL, ~máscara</code> (ej. <code>AND AL, 0FDh</code> borra el bit 1)'],
    ['Invertir el bit k', '<code>x = x ^ (1 &lt;&lt; k)</code>', '<code>XOR AL, máscara</code>'],
    ['Campo en bits 7..1', '<code>(x &gt;&gt; 1) &amp; 0x7F</code>', '<code>SHR AL, 1</code>'],
    ['Armar campo en bits 13..7', '<code>(v &amp; 0x7F) &lt;&lt; 7</code>', '<code>MOV CL, 7</code> / <code>SHL AX, CL</code>'],
], 'small'))
raw('<table class="t bits"><thead><tr><th>bit</th><th>7</th><th>6</th><th>5</th><th>4</th><th>3</th><th>2</th><th>1</th><th>0</th><th>valor</th></tr></thead><tbody>'
    '<tr><td>orden de encender motor (bit 2)</td><td>0</td><td>0</td><td>0</td><td>0</td><td>0</td><td><b>1</b></td><td>0</td><td>0</td><td>04h</td></tr>'
    '<tr><td>+ LED (bit 4)</td><td>0</td><td>0</td><td>0</td><td><b>1</b></td><td>0</td><td>1</td><td>0</td><td>0</td><td>14h</td></tr>'
    '<tr><td>máscara para apagar bit 1</td><td>1</td><td>1</td><td>1</td><td>1</td><td>1</td><td>1</td><td><b>0</b></td><td>1</td><td>FDh</td></tr></tbody></table>')
raw(box('warn', 'Trampas de C', '<p><code>x &amp; 0x01 != 1</code> se evalúa como <code>x &amp; (0x01 != 1)</code>, o sea <code>x &amp; 0</code>: poné paréntesis, <code>(x &amp; 0x01) != 1</code>. <code>&amp;&amp;</code> no es <code>&amp;</code>. Los bytes de puertos van en <code>unsigned char</code>: con <code>char</code> con signo, <code>r &gt;&gt; 1</code> puede dar negativo si el bit 7 está en 1.</p>'))

# ---------- 5 ----------
sec(5, 'E/S aislada y E/S mapeada en memoria')
raw(table(['', 'E/S aislada (separada)', 'E/S mapeada en memoria'], [
    ['Espacio de direcciones', 'Propio, reservado para E/S', 'El mismo que la memoria'],
    ['Instrucciones', 'Especiales: <code>IN</code>, <code>OUT</code>', 'Cualquiera que acceda a memoria'],
    ['Ejemplo (Nota 15)', 'Familia Intel (8086)', 'SPARC y la mayoría de los RISC'],
    ['Detalle', 'El espacio de E/S del PC es chico: la memoria de video se mapea en memoria.', 'Los registros no se comportan como memoria aunque se accedan como tal.'],
]))
raw(asm('''
MOV DX, PUERTO    ; dirección de E/S en DX (o inmediato de 8 bits: IN AL, 60h)
IN  AL, DX        ; leer byte;  IN AX, DX lee palabra
MOV AL, 20
OUT DX, AL        ; escribir byte; OUT DX, AX escribe palabra
'''))
raw(box('warn', 'Qué no hacer', '<p><code>out(P, dato)</code> no se traduce como <code>MOV [P], dato</code>: en el 8086 el puerto no es memoria. Solo AL o AX pueden ser el dato de IN/OUT.</p>'))

# ---------- 6 ----------
sec(6, 'Sondeo, interrupciones y DMA')
raw(svg_timeline())
raw(table(['Técnica', 'Cómo trabaja', 'Costo / cuándo conviene'], [
    ['E/S programada con sondeo (polling, "poleo")', 'La CPU consulta en un loop el registro de estado.', 'Simple, pero desperdicia instrucciones esperando (Nota 16: 199.000 de cada 200.000 en el ejemplo del teclado a 1 MIPS).'],
    ['Interrupciones', 'El controlador avisa; la CPU ejecuta la rutina y vuelve.', 'La CPU hace otra cosa entre eventos. Base de la multitarea y del sistema operativo.'],
    ['DMA', 'Un controlador mueve bloques entre E/S y memoria sin la CPU.', 'Grandes bloques; la CPU programa la transferencia y recibe una interrupción al final.'],
], 'small'))
h3('Sondeo dentro de un sistema con interrupciones (Nota 16, §16.9.2)')
raw(table(['Dónde se consulta el controlador', 'Reacción'], [
    ['En la rutina de un <b>timer</b> periódico', 'Con retardo: hasta un período del timer (ej.: escape de gas a 10 Hz).'],
    ['En el <b>programa principal</b> (loop)', 'Instantánea. Solo en máquina dedicada (ej.: radar del control crucero).'],
]))

# ---------- 7 ----------
sec(7, 'Qué es una interrupción')
raw(table(['Palabra de la definición (Nota 16)', 'Significado'], [
    ['Mecanismo que altera el orden lógico de ejecución', 'La próxima instrucción no es la apuntada por IP sino la primera de la rutina de servicio.'],
    ['Respuesta a un evento externo', 'Lo genera el hardware de E/S (un controlador), no el programa.'],
    ['Asincrónico y fuera de su control', 'El programa no sabe cuándo ni si va a ocurrir: puede caer entre dos instrucciones cualesquiera.'],
]))
p('Definición alternativa: mecanismo que le permite al hardware invocar una rutina fuera del control del programa que se ejecuta. Por eso la rutina debe <b>preservar el contexto</b>: registros, banderas y variables del programa interrumpido.')
p('El 8086 también tiene la entrada <b>NMI</b> (no enmascarable, para eventos críticos como falla de alimentación o error de paridad), interrupciones internas (por ejemplo división por cero) y de software (<code>INT n</code>); todas usan el mismo vector.')

# ---------- 8 ----------
sec(8, 'Pedido por nivel y por flanco; el OR cableado')
raw(svg_or())
raw(table(['Detección', 'La CPU ve un pedido cuando…', 'Con varios controladores en OR'], [
    ['Por nivel', 'INT está en 1. Si sigue en 1 al terminar la rutina, se vuelve a invocar enseguida.', 'Sin riesgo: aunque la rutina atienda solo uno y salga, la entrada sigue en 1 y vuelve a entrar.'],
    ['Por flanco', 'INT pasó de 0 a 1 y todavía no se invocó la rutina.', 'Riesgo: el pedido de B queda tapado por el nivel alto de A. Si la rutina sale con B pendiente, <b>no hay más flancos y se bloquea todo</b>.'],
]))
raw(svg_ff())
p('Circuito equivalente de la entrada INT (Nota 16, §16.4.3): un flip-flop D con D = 1 que toma INT como reloj guarda el flanco; un multiplexor elige INT directo (nivel) o Q (flanco); la CPU borra el FF al invocar la rutina.')
raw(box('warn', 'Lo que NO alcanza (Nota 16)', '<p>"Antes de salir, mirar si B tiene pedido y atenderlo" no resuelve el problema: mientras se atiende a B, A puede volver a pedir y la rutina sale con A pendiente. La estrategia correcta es asegurarse de que <b>INT estuvo en 0 en algún momento</b>.</p>'))
raw(code('''
void interrupt atender(void) {
    unsigned char hubo;
    do {                                   // repetir el recorrido...
        hubo = 0;
        if (in(ESTADO_A) & PEDIDO) { servirA(); hubo = 1; }
        if (in(ESTADO_B) & PEDIDO) { servirB(); hubo = 1; }
        if (in(ESTADO_C) & PEDIDO) { servirC(); hubo = 1; }
    } while (hubo);                        // ...hasta una pasada completa sin pedidos
}
'''))
p('Por qué funciona: un pedido solo baja cuando la rutina lo atiende. Si en una pasada ninguno tenía pedido, en el instante de la primera consulta todos estaban en 0, así que INT estuvo en 0. Cualquier pedido posterior produce un flanco nuevo, el FF lo guarda y la rutina se vuelve a invocar después del IRET.')

# ---------- 9 ----------
sec(9, 'Identificar quién pidió la interrupción')
raw(table(['Mecanismo (Nota 16, §16.6)', 'Cómo funciona', 'Prioridad'], [
    ['Líneas INT independientes', 'Una entrada por controlador (INT0, INT1…). En SPARC van codificadas: 4 líneas con el número del pedido (0 = ninguno).', 'Por número de línea.'],
    ['INT/INTA encadenado (daisy chain)', 'Una INT en OR cableado; INTA pasa de controlador en controlador; el primero con pedido no la propaga y pone su identificador fijo en el bus de datos.', 'Implícita: el más cercano a la CPU. Fracasó porque cada controlador necesitaba un id propio de 8 bits.'],
    ['Controlador de interrupciones (8259)', 'Recibe IRQ0…IRQ7, pide a la CPU por INT; ante INTA pone el identificador configurado para esa IRQ.', 'Configurable; registro ISR para "interrupción de interrupción".'],
    ['Por software', 'Todos en OR a una INT; la rutina recorre los registros de estado buscando el bit de pedido.', 'La da el orden del recorrido: lineal, programable (tabla) o round-robin.'],
], 'small'))
raw(svg_daisy())
p('Respuesta tipo para "solución que usa el 8086" (parcial 25/11/2025, pregunta 4): controlador de interrupciones (8259) + mecanismo INTA; el identificador de 8 bits indexa el vector. "Otra técnica": identificación por software (recorrido de registros de estado) o líneas independientes.')

# ---------- 10 ----------
sec(10, 'Habilitación, prioridades e interrupción de interrupción')
raw(table(['Nombre en la Nota 16', 'Alcance', 'Cómo se controla'], [
    ['<b>Enmascaramiento</b>', 'Todas las interrupciones de la CPU', 'Bit de máscara (IF en x86). Pedido efectivo = INT-interno AND IF. <code>enable()</code>/<code>disable()</code> = <code>STI</code>/<code>CLI</code>.'],
    ['<b>Deshabilitación</b>', 'Un controlador', 'Bit MASK_INT del registro de CONTROL: salida INT = bit INT de ESTADO AND MASK_INT. El bit de ESTADO sigue mostrando el pedido.'],
    ['NMI', 'Pedidos críticos', 'No se puede enmascarar. Los PC en la práctica no la usan.'],
], 'small'))
raw(table(['Hecho', 'Detalle'], [
    ['Al invocar la rutina', 'La CPU pone IF = 0: la rutina empieza con interrupciones enmascaradas y sigue así salvo que ejecute <code>STI</code>.'],
    ['Al retornar (IRET)', 'Vuelve el IF anterior (que era 1, si no no se habría atendido).'],
    ['Al encender la CPU', 'Arranca con interrupciones enmascaradas.'],
    ['Pedidos "simultáneos"', 'Los que llegan entre dos verificaciones de la CPU (o mientras están enmascaradas). Prioridad <b>fija</b>, <b>configurable</b> o <b>sin prioridad</b> (equitativa, round-robin).'],
    ['Interrupción de interrupción', 'Solo si la rutina habilitó las interrupciones. Se acepta si el nivel nuevo es mayor (o mayor o igual) que el actual. Intel lo lleva en el 8259 (registro ISR, In Service Register); SPARC en los bits PIL del registro PS.'],
], 'small'))
raw(box('note', 'Instalación segura en una máquina no dedicada', '<p>Como no sabés si las interrupciones estaban habilitadas, podés guardar FLAGS: <code>PUSHF</code> / <code>CLI</code> / escribir el vector / <code>POPF</code>. Las soluciones oficiales del curso usan <code>CLI</code> … <code>STI</code> en el <code>main</code>, y es lo esperado.</p>'))

# ---------- 11 ----------
sec(11, 'Ciclo de atención en el 8086 con 8259')
raw(svg_ciclo())
raw(table(['Paso que piden las soluciones oficiales', '19/12/2023', '21/12/2017', '19/03/2015', '23/12/2011 (mínimo)'], [
    ['Termina la instrucción actual', '✓', '✓', '✓', '✓'],
    ['Guarda dirección de retorno (IP, CS) y FLAGS', '✓ (antes de INTA)', '✓ (después de INTA)', '✓', '✓'],
    ['Identifica: INTA + identificador en el bus de datos', '✓', '✓', '✓', '✓'],
    ['Obtiene la dirección del vector (4n y 4n+2)', '✓', '✓', '✓', '✓'],
    ['Enmascara las interrupciones', '✓', '✓', '✓ (IF = 0)', '✓'],
    ['Salto lejano a la rutina', '✓', '✓', '✓', '✓'],
], 'small'))
raw(box('note', 'Sobre el orden', '<p>Las soluciones oficiales no coinciden en si se apila antes o después de INTA, y todas se aceptan. En el 8086 real primero van los ciclos INTA, después apila FLAGS, pone IF = 0 y TF = 0, apila CS e IP y lee el vector. La Nota 16 aclara que "termina la instrucción" significa que la CPU consulta INT al final del ciclo, después del <i>write</i> y antes del siguiente <i>fetch</i>.</p>'))

# ---------- 12 ----------
sec(12, 'El vector de interrupciones del 8086')
raw(svg_vector())
raw(table(['Tipo n', '4n (decimal / hex)', 'IP en', 'CS en', 'Dónde aparece'], [
    ['4', '16 / 10h', '0000:0010h', '0000:0012h', 'Práctico 10, ej. 1B (teclado)'],
    ['8', '32 / 20h', '0000:0020h', '0000:0022h', 'Examen 11/02/2026 (timer)'],
    ['9', '36 / 24h', '0000:0024h', '0000:0026h', 'Práctico 10, ej. 3 (gas)'],
    ['13 y 14', '52 / 34h y 56 / 38h', '…34h, …38h', '…36h, …3Ah', 'Práctico 10, ej. 4'],
    ['15', '60 / 3Ch', '0000:003Ch', '0000:003Eh', 'Parcial 25/11/2025 (DMA)'],
    ['40', '160 / A0h', '0000:00A0h', '0000:00A2h', 'Examen 11/02/2026 (nuevoByte)'],
], 'small'))
p('Propósito (examen 29/07/2013): es la estructura que asocia cada identificador de interrupción con la dirección de su rutina de atención. Al recibir la interrupción, la CPU usa el identificador como índice. En SPARC, en cambio, el identificador × 16 + Trap Base Register da directamente las primeras 4 instrucciones de la rutina.')

# ---------- 13 ----------
sec(13, 'Instalar una rutina')
raw(asm('''
CLI                                        ; que no llegue una interrupción con el vector a medias
XOR AX, AX
MOV ES, AX                                 ; ES = 0000h: segmento de la tabla
MOV WORD PTR ES:[4*N],   OFFSET rutina     ; primero IP (desplazamiento)
MOV WORD PTR ES:[4*N+2], SEGMENT rutina    ; después CS (segmento)
STI
'''))
raw(table(['Ejercicio', 'Cálculo', 'Valores elegidos'], [
    ['Práctico 10, ej. 3C: tipo 9, rutina en 3340Ah', '33400h + 000Ah = 3340Ah', 'ES:[24h] = 000Ah, ES:[26h] = 3340h (también vale CS = 3300h, IP = 040Ah)'],
    ['Práctico 10, ej. 1B: tipo 4, rutina en 41024h', '41020h + 0004h', 'ES:[10h] = 0004h, ES:[12h] = 4102h'],
    ['Práctico 10, ej. 4C: tipos 13 y 14 en 55900h y 5600Ch, <b>mismo CS</b>', 'CS = 5590h → 55900h; 5600Ch − 55900h = 070Ch', 'ES:[34h] = 0000h, ES:[36h] = 5590h; ES:[38h] = 070Ch, ES:[3Ah] = 5590h'],
], 'small'))
raw(box('key', 'Una dirección física, muchos pares CS:IP', '<p>Física = CS × 16 + IP. Si la letra no fija el segmento, elegí CS = los 4 primeros dígitos hex de la física y IP = el último (3340Ah → 3340h:000Ah). Si pide el mismo CS para dos rutinas, tomá el CS de la menor y calculá cada IP como la diferencia.</p>'))

# ---------- 14 ----------
sec(14, 'Qué guarda el hardware y por qué IRET no es RET')
raw(svg_stack())
raw(table(['Contexto', '¿Lo guarda el 8086?', 'Qué hace la rutina'], [
    ['IP, CS (dirección de retorno)', 'Sí', 'No tocarlos.'],
    ['FLAGS (banderas, IF, TF)', 'Sí', 'No tocarlo; IRET lo restaura.'],
    ['AX, BX, CX, DX, SI, DI, BP, DS, ES', 'No', 'PUSH al entrar y POP en orden inverso de cada registro que modifique. No existe <code>PUSH AL</code>: se salva AX.'],
], 'small'))
raw(table(['Retorno', 'Saca del stack', 'Uso'], [
    ['<code>RET</code> (cercano)', 'IP', 'Procedimiento cercano (por ejemplo <code>activarBomba</code>).'],
    ['<code>RETF</code>', 'IP y CS', 'Procedimiento lejano.'],
    ['<code>IRET</code>', 'IP, CS y FLAGS', '<b>Rutina de interrupción.</b> Con RET quedan CS y FLAGS en el stack y se vuelve mal.'],
], 'small'))
p('Taller 10: si la rutina no salva un registro que modifica, el programa interrumpido encuentra un valor cambiado "sin razón" (por ejemplo AX después de un <code>IN AL, DX</code>) y falla de forma imposible de depurar. En una máquina <b>dedicada</b> los programadores pueden acordar qué registros usa cada parte y evitar salvarlos (Nota 16, §16.9.1.2).')

# ---------- 15 ----------
sec(15, 'Variables globales de la rutina con CS:')
raw(table(['Registro de segmento', 'Al entrar a la rutina vale…', '¿Sirve para las variables de la rutina?'], [
    ['CS', 'El segmento de la rutina (lo cargó el vector)', '<b>Sí.</b> Si las variables se definen junto al código (<code>DB</code>/<code>DW</code>), <code>CS:[var]</code> siempre apunta bien.'],
    ['DS', 'Lo que tenía el programa interrumpido', 'No: puede ser el segmento de datos de otro programa.'],
    ['ES', 'Cualquier cosa', 'Solo si la rutina lo carga (o si la letra fija datos relativos a ES, como en el Práctico 10, ej. 2).'],
    ['SS:SP', 'El stack del interrumpido', 'Es donde quedan la dirección de retorno y los registros salvados.'],
], 'small'))
raw(asm('''
ticks   DW 0                    ; variable definida junto al código (Práctico 10, ej. 0.2: DB byte, DW palabra, DUP repite)
nombre  DB 24 DUP(0)            ; char nombre[24] en 0
tiempo  PROC FAR
        INC WORD PTR CS:[ticks] ; CS: en vez de DS:
        IRET
tiempo  ENDP
'''))

# ---------- 16 ----------
sec(16, 'Máquina dedicada y no dedicada')
raw(table(['', 'Dedicada', 'No dedicada'], [
    ['Qué hay en la máquina (Nota 16)', 'Un solo sistema, programado por un equipo o equipos coordinados.', 'Muchos programas de equipos distintos, sin coordinación.'],
    ['Dónde va la lógica', 'En el <code>main</code>, en las rutinas o repartida.', '<b>Solo en las rutinas.</b> Un loop infinito captura la CPU (100 % de uso).'],
    ['El <code>main</code>', 'Inicializa, instala, habilita y queda en <code>while (1)</code> (vacío o con trabajo).', 'Inicializa, instala, habilita y <b>retorna</b> (<code>RET</code>).'],
    ['Registros', 'Se puede acordar no salvarlos; la rutina puede avisar al main con una variable.', 'Se salvan a rajatabla todos los que se usan.'],
    ['Exámenes recientes', '15/12/2025 (crucero), 13/02/2025 (cartel), Taller 9, Práctico 10 ej. 3', '<b>23/07/2025 (balanza), 11/02/2026 (receptor)</b>, parcial 2025 (DMA), Práctico 10 ej. 2, 23/12/2014'],
], 'small'))
raw(table(['Estrategia (Nota 16, §16.9.2)', 'Dedicada', 'No dedicada'], [
    ['Toda la lógica en el main; las rutinas solo marcan banderas', '✓ (la más fácil de depurar)', '✗'],
    ['Toda la lógica en las rutinas', '✓ main con loop infinito', '✓ main instala y termina'],
    ['Mixta', '✓ pero engorrosa de depurar', '✗'],
], 'small'))
raw(code('''
void main(void) {
    disable();                 // CLI
    // instalar las rutinas en el vector
    // inicializar variables y salidas (displays apagados, motores detenidos)
    enable();                  // STI
    while (1) { }              // SOLO si es dedicada; si no es dedicada, main termina acá
}
'''))
raw(box('warn', 'Si la letra no lo dice', '<p>SnackArk (23/07/2026) no aclara si es dedicada. Poner toda la lógica en las rutinas funciona en los dos casos; aclará en la hoja qué supusiste.</p>'))

# ---------- 17 ----------
sec(17, 'El C de E/S que usa el curso')
raw(table(['Construcción', 'Significado', '8086'], [
    ['<code>dato = in(P)</code>', 'Leer puerto (ancho según la letra)', '<code>MOV DX, P</code> / <code>IN AL, DX</code> (o AX)'],
    ['<code>out(P, v)</code>', 'Escribir puerto', '<code>MOV DX, P</code> / <code>MOV AL, v</code> / <code>OUT DX, AL</code>'],
    ['<code>void interrupt f()</code>', 'Rutina de atención', '<code>f PROC FAR</code> … <code>IRET</code>'],
    ['<code>disable()</code> / <code>enable()</code>', 'Enmascarar / habilitar', '<code>CLI</code> / <code>STI</code>'],
    ['<code>#define</code>', 'Puertos, máscaras, estados, límites', '<code>EQU</code>'],
], 'small'))
raw(table(['Tipo', 'Bytes', 'Rango sin signo', 'Usalo para'], [
    ['<code>unsigned char</code>', '1', '0 … 255', 'Puertos de 8 bits, estados, contadores &lt; 256'],
    ['<code>unsigned short</code> (int en 8086)', '2', '0 … 65535', 'Contadores hasta 65535 (300 tics, 1000 ms)'],
    ['<code>unsigned long</code>', '4', '0 … 4294967295', '144000 tics (crucero), 100000 tics (cartel), pesos de 5 dígitos'],
], 'small'))
p('En el 8086 del curso <code>int</code> es de 16 bits (máximo 32767 con signo). Elegí el tipo por el <b>máximo posible</b>. <code>volatile</code> (no lo usa el curso) indica que la variable cambia fuera del flujo normal; no la vuelve atómica.')

# ---------- 18 ----------
sec(18, 'Receta para cualquier problema de E/S')
raw(table(['Paso', 'Qué anotar', 'Pregunta de control'], [
    ['1. Puertos', 'Nombre, ancho, L / E / L-E, bits, "se borra al leer"', '¿Qué puedo leer? ¿Qué no puedo releer?'],
    ['2. Eventos', 'Cada rutina, cuándo ocurre y (si se compila) su número', '¿Qué dispara cada rutina?'],
    ['3. ¿Dedicada?', 'Dónde va la lógica y qué hace el main', '¿Termina el main o queda en loop?'],
    ['4. Estados', 'Estados y tabla estado × evento', '¿Qué hace cada evento en cada estado?'],
    ['5. Tiempo', 'Plazos → tics; desde qué evento se cuenta; tipo del contador', '¿Cuándo se reinicia? ¿Cabe en 16 bits?'],
    ['6. Salidas', 'Valor completo de cada puerto en cada caso', '¿Qué bits preservo? ¿Es de solo escritura?'],
    ['7. Variables', 'Globales que sobreviven entre eventos (y su tamaño)', '¿Qué necesito recordar?'],
    ['8. Casos borde', 'Límites exactos, eventos en estados inesperados', '¿Qué pasa justo en 20 ms, en 5 min, sin vueltas?'],
], 'small'))
raw(table(['Evento', 'Estado', 'Lee', 'Actualiza', 'Escribe / próximo estado'], [
    ['confirmar()', 'LIBRE', 'PRODUCTO', 'saldo, ticks', 'DISPLAY / COBRANDO'],
    ['moneda()', 'COBRANDO', 'VALOR_MONEDA', 'saldo, ticks', 'DISPLAY, CTRL_MONEDA / COBRANDO o ENTREGA'],
    ['reloj()', 'ENTREGA', '—', 'ticks', 'CTRL_CILINDRO = 0 / LIBRE'],
], 'small'))
p('La tabla de abajo es el borrador que conviene hacer en la hoja antes de escribir C (ejemplo: SnackArk). Si se completa sin contradicciones, el código sale casi traducido.')

# ---------- 19 ----------
sec(19, 'Temporizadores: de segundos a tics')
raw(table(['Frecuencia', '1 tic', 'Plazo', 'Tics', 'Tipo'], [
    ['1 Hz', '1 s', '5 min (SnackArk)', '300', 'unsigned short'],
    ['10 Hz', '100 ms', '30 s (gas)', '300', 'unsigned short'],
    ['1 kHz', '1 ms', '20 ms (receptor)', '20', 'unsigned char / short'],
    ['20 kHz', '50 µs', 'hasta 1 km/h entre vueltas (crucero)', '144000', '<b>unsigned long</b>'],
    ['400 kHz', '2,5 µs', '250 ms (cartel)', '100000', '<b>unsigned long</b>'],
    ['50 Hz', '20 ms', '1 s', '50', 'unsigned char'],
], 'small'))
raw(svg_ventana())
p('Con un timer, <code>tics = k</code> significa que pasaron entre k y k+1 períodos desde el evento de referencia. La solución oficial del receptor (11/02/2026) descarta con <code>tics &gt;= 20</code>; seguí ese criterio. Reiniciá el contador en el evento desde el que se mide (cada byte, cada moneda, al empezar una entrega) y saturalo si puede quedar contando mucho tiempo.')

# ---------- 20 ----------
sec(20, 'Compilar C a 8086')
raw(table(['C', '8086', 'Detalle'], [
    ['<code>x = 0;</code>', '<code>MOV BYTE PTR CS:[x], 0</code>', 'BYTE o WORD según el tipo'],
    ['<code>x++;</code>', '<code>INC WORD PTR CS:[x]</code>', ''],
    ['<code>if (x == k)</code>', '<code>CMP … , k</code> / <code>JNE sino</code>', 'Saltar al else con la condición negada'],
    ['<code>if (x &lt; k)</code> sin signo', '<code>CMP</code> / <code>JB</code> (o <code>JAE</code> para negar)', 'Con signo: <code>JL</code> / <code>JGE</code>'],
    ['<code>if (x &gt; k)</code> sin signo', '<code>CMP</code> / <code>JA</code>', 'Con signo: <code>JG</code>'],
    ['<code>v[i] = a;</code> (byte)', '<code>MOV BL, CS:[i]</code> / <code>XOR BH, BH</code> / <code>MOV CS:[v+BX], AL</code>', 'Índice en BX, SI o DI'],
    ['<code>for (i = 0; i &lt; 16; i++)</code>', 'contador en registro + <code>CMP</code> / <code>JB</code>', 'Usar nombres de etiqueta que no sean palabras de C'],
    ['<code>out(P + i, v)</code>', '<code>MOV DX, P</code> … <code>INC DX</code> en el loop', 'La dirección del puerto puede calcularse'],
], 'small'))
raw(asm('''
rutina  PROC FAR
        PUSH AX                ; salvar TODO lo que se modifica
        PUSH BX
        PUSH DX
        ; leer UNA vez el puerto que se borra al leer
        ; variables globales con CS:
        POP DX                 ; orden inverso
        POP BX
        POP AX
        IRET
rutina  ENDP
'''))

# ---------- 21 ----------
sec(21, 'Instalar y compilar el main')
raw(table(['', 'Dedicada', 'No dedicada (11/02/2026, parcial 2025)'], [
    ['Inicio', '<code>CLI</code>, ES = 0, instalar, inicializar variables y salidas, <code>STI</code>', 'Igual'],
    ['Fin', '<code>bucle: JMP bucle</code>', '<code>RET</code> (main es un procedimiento que vuelve)'],
    ['Variables', 'Junto al código, con <code>DB</code>/<code>DW</code>/<code>DUP</code>', 'Igual (la errata oficial <code>db 0 dup(16)</code> reserva 1 byte con 16: lo correcto es <code>DB 16 DUP(0)</code>)'],
]))

brk()
# ---------- 22 ----------
sec(22, 'Práctico 9, ej. 2: bomba de agua (sondeo, sin interrupciones)')
raw('<table class="t bits"><thead><tr><th>Puerto BOMBA (lectura/escritura)</th><th>bit 4</th><th>bit 2</th><th>bit 0</th></tr></thead><tbody>'
    '<tr><td>Significado</td><td>LED (lo escribe la CPU)</td><td>orden de encender (CPU)</td><td>sensor: 1 = activa (lo pone el hardware)</td></tr>'
    '<tr><td>activarBomba()</td><td>1 después de confirmar</td><td>1</td><td>esperar a que valga 1</td></tr>'
    '<tr><td>desactivarBomba()</td><td>0 después de confirmar</td><td>0</td><td>esperar a que valga 0</td></tr></tbody></table>')
raw(code('''
#define ORDEN  0x04   // bit 2
#define ACTIVA 0x01   // bit 0, sensor
#define LED    0x10   // bit 4

void activarBomba(void) {
    out(BOMBA, in(BOMBA) | ORDEN);            // leer-modificar-escribir: no tocar otros bits
    while ((in(BOMBA) & ACTIVA) == 0) { }     // sondeo hasta que el sensor confirme
    out(BOMBA, in(BOMBA) | LED);              // activa: encender LED
}

void desactivarBomba(void) {
    out(BOMBA, in(BOMBA) & ~ORDEN);           // ordenar apagado
    while ((in(BOMBA) & ACTIVA) != 0) { }     // esperar que el sensor marque 0
    out(BOMBA, in(BOMBA) & ~LED);             // desactivada: apagar LED
}
'''))
raw(asm('''
activarBomba PROC              ; Práctico 10, ej. 1A (procedimiento común: termina en RET)
        PUSH AX
        PUSH DX
        MOV  DX, BOMBA
        IN   AL, DX
        OR   AL, 04h           ; orden de encender
        OUT  DX, AL
esperar: IN  AL, DX
        TEST AL, 01h           ; ¿sensor en 1?
        JZ   esperar
        OR   AL, 10h           ; AL tiene el valor recién leído: agregar LED
        OUT  DX, AL
        POP  DX
        POP  AX
        RET
activarBomba ENDP
'''))
raw(box('warn', 'Errores de la versión anterior y de resoluciones de estudiantes', '<p>La letra no menciona ninguna interrupción: inventar <code>interrupcionBomba()</code> cambia el problema. Escribir <code>out(BOMBA, 4)</code> en un puerto de lectura/escritura pisa los demás bits. En la resolución de estudiantes, <code>while (in(BOMBA) &amp; 0x01 != 1)</code> está mal por precedencia (§4).</p>'))

# ---------- 23 ----------
sec(23, 'Taller 9, ej. 2 (y examen 22/07/2022): caminador Fit-Flop')
raw(table(['Puerto / evento', 'Tipo', 'Contenido'], [
    ['BOTONES', '8 bits, solo lectura, se borra al leer', 'bit 2 = 11 km/h, bit 1 = 5 km/h, bit 0 = detener (uno por lectura)'],
    ['MOTOR', '8 bits, solo escritura', 'bit 0 = encendido; bits 7..1 = velocidad objetivo en décimas (110)'],
    ['DISPLAY_HI', '16 bits, solo escritura', 'bit 15 alarma, bit 14 motor, bits 13..7 velocidad del último segundo (décimas)'],
    ['DISPLAY_LO', '16 bits, solo escritura', 'segundos desde que arrancó el motor'],
    ['cinta()', 'interrupción', 'pasaron 10 cm'],
    ['tiempo()', 'interrupción a 1 Hz', 'actualizar display, medir velocidad, plazo de 30 s'],
], 'small'))
raw('<pre class="code">velocidad: p pulsos/s × 10 cm = 10p cm/s;   1 km/h ≈ 30 cm/s   →   km/h = 10p / 30 = p / 3   →   décimas = 10p / 3</pre>')
raw(code('''
unsigned short pulsos = 0, segundos = 0;
unsigned char motor = 0, objetivo = 0, alarma = 0, plazo = 0, vel10 = 0;

void interrupt cinta(void) { pulsos++; }

void interrupt hay_boton(void) {
    unsigned char b = in(BOTONES);                 // una sola lectura
    alarma = 0;                                    // cualquier botón apaga la alarma
    if (b & 0x04 || b & 0x02) {
        if (!motor) segundos = 0;                  // arranca: el tiempo empieza de cero
        motor = 1;
        objetivo = (b & 0x04) ? 110 : 50;
        plazo = 0;                                 // nuevo plazo de 30 s
    } else if (b & 0x01) {
        motor = 0; objetivo = 0;
    }
    out(MOTOR, (objetivo << 1) | motor);           // solo escritura: byte completo
}

void interrupt tiempo(void) {                      // 1 Hz
    unsigned long v = (10UL * pulsos) / 3;         // décimas de km/h
    pulsos = 0;
    vel10 = (v > 127) ? 127 : v;                   // el campo tiene 7 bits
    if (motor) segundos++;
    if (motor && plazo < 30 && ++plazo == 30) {
        unsigned char dif = (vel10 > objetivo) ? vel10 - objetivo : objetivo - vel10;
        if (dif > 5) alarma = 1;                   // más de 0,5 km/h
    }
    out(DISPLAY_HI, ((unsigned short)alarma << 15) | ((unsigned short)motor << 14)
                    | ((unsigned short)vel10 << 7));
    out(DISPLAY_LO, segundos);
}

void main(void) { disable(); /* instalar */ out(MOTOR, 0); enable(); while (1) { } }   // dedicada
'''))

# ---------- 24 ----------
sec(24, 'Práctico 10, ej. 3: escape de gas (C y 8086)')
raw(table(['Situación', 'ACCESORIO bit 0 (extractor)', 'ACCESORIO bit 1 (válvula)', 'ticks'], [
    ['Sin gas', '0', 'no se toca', '0'],
    ['Empieza el escape', '1', 'no se toca', '0, y cuenta a 10 Hz'],
    ['Escape de <b>más de 30 s</b>', '1', '<b>0 = cerrar</b> (y recordar cerrada)', 'deja de contar'],
    ['Termina el escape', '0', 'sigue cerrada (solo se abre a mano)', '0'],
], 'small'))
raw(code('''
unsigned char gas = 0, cerrada = 0;
unsigned short ticks = 0;                          // 10 Hz: 1 tic = 100 ms; 30 s = 300 tics

void interrupt tiempo(void) {
    unsigned char acc = in(ACCESORIO);             // lectura/escritura: preservar reservados
    if (in(SENSOR) & 0x01) {                       // gas peligroso
        if (!gas) { gas = 1; ticks = 0; }
        acc |= 0x01;                               // extractor encendido
        if (!cerrada && ++ticks > 300) {           // "más de 30 s"
            acc &= 0xFD;                           // bit 1 = 0: cerrar válvula
            cerrada = 1;
        }
    } else {
        gas = 0; ticks = 0;
        acc &= 0xFE;                               // extractor apagado; la válvula no se toca
    }
    out(ACCESORIO, acc);
}

void main(void) { disable(); /* instalar tiempo() */ enable(); while (1) { } }   // dedicada
'''))
raw(asm('''
gas     DB 0
cerrada DB 0
ticks   DW 0
tiempo  PROC FAR
        PUSH AX
        PUSH BX
        PUSH DX
        MOV  DX, ACCESORIO
        IN   AL, DX
        MOV  BL, AL                    ; BL = copia de ACCESORIO
        MOV  DX, SENSOR
        IN   AL, DX
        TEST AL, 01h
        JZ   sinGas
        CMP  BYTE PTR CS:[gas], 0
        JNE  sigue
        MOV  BYTE PTR CS:[gas], 1
        MOV  WORD PTR CS:[ticks], 0
sigue:  OR   BL, 01h                   ; extractor encendido
        CMP  BYTE PTR CS:[cerrada], 0
        JNE  escribir
        INC  WORD PTR CS:[ticks]
        CMP  WORD PTR CS:[ticks], 300
        JBE  escribir                  ; hasta 300 tics no se cierra
        AND  BL, 0FDh                  ; cerrar válvula
        MOV  BYTE PTR CS:[cerrada], 1
        JMP  escribir
sinGas: MOV  BYTE PTR CS:[gas], 0
        MOV  WORD PTR CS:[ticks], 0
        AND  BL, 0FEh                  ; extractor apagado
escribir: MOV DX, ACCESORIO
        MOV  AL, BL
        OUT  DX, AL
        POP  DX
        POP  BX
        POP  AX
        IRET
tiempo  ENDP
'''))
p('Instalación (parte C): tipo 9, rutina en 3340Ah → <code>ES:[24h] = 000Ah</code>, <code>ES:[26h] = 3340h</code> (§13). La letra dice "más de 30 segundos": con <code>&gt; 300</code> se cierra en el tic 301; usar <code>&gt;= 300</code> también se acepta si se aclara.')

brk()
# ---------- 25 ----------
sec(25, 'Examen 15/12/2025, problema 2: velocidad crucero (dedicada)')
raw(table(['Puerto / evento', 'Tipo', 'Contenido'], [
    ['VEL_OBJ', 'byte, solo lectura, se pierde al leer', 'velocidad objetivo en km/h; 0 = desactivar'],
    ['RADAR', 'byte, solo lectura, se lee cuando se quiera', 'bit 0 = lectura válida; bits 7..1 = distancia en metros'],
    ['CRUCERO', 'byte, solo escritura', 'bit 0 = control activo; bit 1 = acelerar (1) / frenar (0); bit 7 = alarma'],
    ['seteoVel()', 'interrupción', 'el usuario confirmó una velocidad'],
    ['vuelta()', 'interrupción', 'la rueda dio una vuelta: 2 m'],
    ['tiempo()', 'interrupción a 20 kHz', '1 tic = 50 µs'],
], 'small'))
raw('<pre class="code">v = 2 m / (t / 20000 s) = 40000 / t  m/s  =  144000 / t  km/h        1 km/h ⇒ t = 144000 tics  (no cabe en 16 bits)</pre>')
raw(table(['Condición del radar (lectura válida)', 'Acción'], [
    ['distancia &lt; 3 m', 'Desactivar crucero y encender alarma.'],
    ['3 ≤ distancia &lt; 30 m', 'Objetivo momentáneo = VelObjetivo × distancia / 30 (multiplicar antes de dividir).'],
    ['distancia ≥ 30 m (o lectura no válida)', 'Objetivo original; si había alarma, se apaga (el crucero no se reactiva solo).'],
    ['Alarma encendida y llega seteoVel()', 'Leer VEL_OBJ igual (se consume) e ignorar el pedido.'],
], 'small'))
raw(code('''
#define K_VEL 144000UL
unsigned char velObj = 0, activo = 0, alarma = 0, velocidad = 0;
unsigned long tics = 0;

void interrupt tiempo(void) {                 // 20 kHz
    if (tics < K_VEL) tics++;
    else velocidad = 0;                       // más de 144000 tics sin vuelta: detenido
}
void interrupt vuelta(void) {                 // 2 m recorridos
    if (tics > 0) { unsigned long v = K_VEL / tics; velocidad = (v > 255) ? 255 : v; }
    tics = 0;
}
void interrupt seteoVel(void) {
    unsigned char v = in(VEL_OBJ);            // leer siempre: el valor se pierde
    if (alarma) return;                       // con alarma se ignora
    velObj = v;
    activo = (v != 0);
}
void main(void) {
    disable(); /* instalar las 3 rutinas */ out(CRUCERO, 0); enable();
    while (1) {                               // dedicada: lógica en el main
        unsigned char r = in(RADAR), ok = r & 0x01, d = r >> 1, sal;
        unsigned short obj = velObj;
        if (ok && d < 3) { activo = 0; alarma = 1; }
        else if (alarma && (!ok || d >= 30)) alarma = 0;
        if (ok && d < 30) obj = (unsigned short)velObj * d / 30;
        sal = alarma ? 0x80 : 0;
        if (activo) { sal |= 0x01; if (velocidad < obj) sal |= 0x02; }
        out(CRUCERO, sal);
    }
}
'''))
raw(box('warn', 'Erratas de la solución oficial (no copiar)', '<p><code>vel_actual</code> declarada y <code>vel_act</code> usada; <code>0,002 * (20000 * 3600 / tics)</code> usa el operador coma (vale 2) y <code>20000*3600</code> desborda 16 bits; <code>tics</code> int desborda y la velocidad queda congelada si el auto se detiene; <code>if (vel_obj = 0)</code> asigna; <code>char r</code> con signo; <code>r &lt;= 3</code> prende la alarma también en 3 m. La idea (loop que lee el radar y elige acelerar o frenar) es la correcta.</p>'))

# ---------- 26 ----------
sec(26, 'Examen 11/02/2026, problema 1: receptor de mensajes (no dedicada, C y 8086)')
raw(table(['Puerto / evento', 'Contenido'], [
    ['MENSAJE_ENTRADA', 'byte, solo lectura, se borra al leer'],
    ['nuevoByte()', 'interrupción tipo <b>40</b>: hay un byte'],
    ['MENSAJE_SALIDA … +15', '16 bytes, solo escritura: el mensaje completo'],
    ['tiempo()', 'interrupción tipo <b>8</b>, timer de 1 kHz (1 tic = 1 ms)'],
    ['Regla', '16 bytes; desde el primero, cada byte debe llegar como máximo 20 ms después del anterior; si no, se descarta lo recibido <b>y</b> el byte tardío'],
], 'small'))
raw(code('''
unsigned char mensaje[16];
unsigned char recibidos = 0;
unsigned short tics = 0;                       // ms desde el byte anterior

void main(void) { disable(); /* tipo 8: tiempo, tipo 40: nuevoByte */ enable(); }   // no dedicada: retorna

void interrupt tiempo(void) { if (tics < 20) tics++; }        // satura en 20

void interrupt nuevoByte(void) {
    unsigned char b = in(MENSAJE_ENTRADA);     // una sola lectura
    if (recibidos > 0 && tics >= 20) {
        recibidos = 0;                         // descartar el parcial y el byte tardío
    } else {
        mensaje[recibidos++] = b;
        if (recibidos == 16) {
            unsigned char i;
            for (i = 0; i < 16; i++) out(MENSAJE_SALIDA + i, mensaje[i]);
            recibidos = 0;
        }
    }
    tics = 0;                                  // medir desde este byte
}
'''))
raw(asm('''
mensaje   DB 16 DUP(0)
recibidos DB 0
tics      DW 0
main    PROC
        CLI
        XOR  AX, AX
        MOV  ES, AX
        MOV  WORD PTR ES:[32],  OFFSET tiempo      ; tipo 8:  4 × 8  = 32
        MOV  WORD PTR ES:[34],  SEGMENT tiempo
        MOV  WORD PTR ES:[160], OFFSET nuevoByte   ; tipo 40: 4 × 40 = 160
        MOV  WORD PTR ES:[162], SEGMENT nuevoByte
        STI
        RET                                        ; no dedicada
main    ENDP
tiempo  PROC FAR
        CMP  WORD PTR CS:[tics], 20
        JAE  finT                                  ; saturado
        INC  WORD PTR CS:[tics]
finT:   IRET                                       ; no modifica registros (FLAGS lo restaura IRET)
tiempo  ENDP
nuevoByte PROC FAR
        PUSH AX
        PUSH BX
        PUSH DX
        MOV  DX, MENSAJE_ENTRADA
        IN   AL, DX
        CMP  BYTE PTR CS:[recibidos], 0
        JE   guardar
        CMP  WORD PTR CS:[tics], 20
        JB   guardar
        MOV  BYTE PTR CS:[recibidos], 0            ; tardío: descartar
        JMP  reiniciar
guardar: XOR BX, BX
        MOV  BL, CS:[recibidos]
        MOV  CS:[mensaje+BX], AL
        INC  BYTE PTR CS:[recibidos]
        CMP  BYTE PTR CS:[recibidos], 16
        JNE  reiniciar
        XOR  BX, BX
        MOV  DX, MENSAJE_SALIDA
copiar: MOV  AL, CS:[mensaje+BX]
        OUT  DX, AL
        INC  DX
        INC  BX
        CMP  BX, 16
        JB   copiar
        MOV  BYTE PTR CS:[recibidos], 0
reiniciar: MOV WORD PTR CS:[tics], 0
        POP  DX
        POP  BX
        POP  AX
        IRET
nuevoByte ENDP
'''))
raw(box('warn', 'Erratas de la solución oficial', '<p>La lógica es correcta, pero: <code>mensaje db 0 dup(16)</code> reserva 1 byte (va <code>16 DUP(0)</code>); <code>IN AL, DX,</code> tiene una coma de más; <code>interupt</code> está mal escrito; usa <code>JL</code>/<code>JLE</code> (con signo) donde corresponde <code>JB</code>/<code>JBE</code> (funciona porque los valores son chicos); etiquetas <code>else</code> y <code>for</code> confunden.</p>'))

# ---------- 27 ----------
sec(27, 'Examen 23/07/2026, problema 1: máquina expendedora SnackArk')
raw(svg_snack())
raw(table(['Puerto', 'Tipo', 'Contenido'], [
    ['VALOR_MONEDA', '8 bits, solo lectura', 'valor de la moneda (interrupción moneda())'],
    ['PRODUCTO', '8 bits, solo lectura, se borra al leer', 'producto 1…255, válido al llegar confirmar()'],
    ['CTRL_CILINDRO', '8 bits, solo escritura', 'cilindro a girar; 0 detiene todos'],
    ['CTRL_MONEDA', '8 bits, solo escritura', 'bit 0: 0 guarda en la caja, 1 devuelve'],
    ['DISPLAY', '8 bits, solo escritura', 'monto restante'],
    ['reloj()', '1 Hz', '5 min sin monedas = 300 tics; entrega = 5 tics'],
], 'small'))
raw(code('''
#define LIBRE 0
#define COBRANDO 1
#define ENTREGA 2
#define GUARDAR 0
#define DEVOLVER 1
unsigned char estado = LIBRE, saldo = 0, producto = 0;
unsigned short ticks = 0;

void main(void) { disable(); out(DISPLAY, 0); out(CTRL_CILINDRO, 0); /* instalar */ enable(); }

void interrupt confirmar(void) {
    if (estado != LIBRE) return;
    producto = in(PRODUCTO);                  // válido ahora; se borra al leer
    saldo = COSTO_PROD;  out(DISPLAY, saldo);
    ticks = 0;  estado = COBRANDO;
}
void interrupt cancelar(void) {
    if (estado != COBRANDO) return;
    out(CTRL_MONEDA, DEVOLVER);  out(DISPLAY, 0);  estado = LIBRE;
}
void interrupt moneda(void) {
    unsigned char v = in(VALOR_MONEDA);
    if (estado != COBRANDO) { out(CTRL_MONEDA, DEVOLVER); return; }   // fuera de pago: devolver
    ticks = 0;                                // 5 min se cuentan desde la última moneda
    if (v >= saldo) {                         // alcanza o supera: no hay cambio
        saldo = 0;  out(DISPLAY, 0);
        out(CTRL_MONEDA, GUARDAR);
        out(CTRL_CILINDRO, producto);
        estado = ENTREGA;                     // ticks = 0: empiezan los 5 s
    } else {
        saldo = saldo - v;  out(DISPLAY, saldo);
    }
}
void interrupt reloj(void) {
    if (estado == LIBRE) return;
    ticks++;
    if (estado == COBRANDO && ticks > 300) {          // más de 5 min sin monedas
        out(CTRL_MONEDA, GUARDAR);  out(DISPLAY, 0);  estado = LIBRE;
    } else if (estado == ENTREGA && ticks >= 5) {      // 5 s girando
        out(CTRL_CILINDRO, 0);  estado = LIBRE;
    }
}
'''))
raw(box('warn', 'Erratas de la solución oficial', '<p>Usa los puertos CAJA y CILINDRO, que no existen (son CTRL_MONEDA y CTRL_CILINDRO); <code>if estado = LIBRE</code> asigna; incrementa <code>tick</code> y compara <code>ticks</code>; vuelve a un estado INICIAL no definido; usa <code>moneda</code> como variable dentro de <code>moneda()</code>; <code>saldo</code> es <code>char</code> con signo. La estructura de estados es la correcta.</p>'))

brk()
# ---------- 28 ----------
sec(28, 'Examen 23/07/2025, problema 2: balanza (máquina NO dedicada)')
raw(svg_trama())
raw(svg_balanza_fsm())
raw(table(['Puerto / evento', 'Contenido'], [
    ['BALANZA', 'byte de solo lectura; interrupción datoBalanza() por cada byte'],
    ['PESO_NETO + n, n = 0…4', 'bytes de solo escritura; n = 4 es el dígito más significativo; bit 7 enciende el display, bits 6..0 = 7 segmentos'],
    ['digito7Segmentos(d)', 'función dada: dígito decimal → patrón de 7 segmentos'],
    ['Reglas', 'Peso neto = medido − tara (tara &lt; medido). Mostrar solo los dígitos significativos; si el neto es 0, un único 0. Display apagado hasta recibir datos válidos. Validar el formato.'],
], 'small'))
raw(code('''
#define STX 0x02
#define ETX 0x03
#define ERRORES 0x0E                   // bit 1 negativo, bit 2 fuera de rango, bit 3 movimiento
#define E_STX 0
#define E_ESTADO 1
#define E_PESO 2
#define E_TARA 3
#define E_ETX 4
unsigned char estado = E_STX, est, n;
unsigned char peso[5], tara[5];        // índice 0 = primero recibido = menos significativo

void main(void) {                      // NO dedicada: instala y retorna
    unsigned char i;
    disable();
    // instalar datoBalanza()
    for (i = 0; i < 5; i++) out(PESO_NETO + i, 0);   // display apagado
    estado = E_STX;
    enable();
}

void mostrar(void) {
    unsigned long p = 0, t = 0, neto;  // 99999 no cabe en 16 bits
    unsigned char i;
    for (i = 5; i > 0; i--) {          // del más significativo (índice 4) al menos
        p = p * 10 + (peso[i - 1] - '0');
        t = t * 10 + (tara[i - 1] - '0');
    }
    neto = p - t;
    for (i = 0; i < 5; i++) {          // PESO_NETO + 0 = unidades
        unsigned char d = neto % 10;
        if (neto != 0 || i == 0) out(PESO_NETO + i, 0x80 | digito7Segmentos(d));
        else                     out(PESO_NETO + i, 0);        // cero a la izquierda: apagado
        neto = neto / 10;
    }
}

void interrupt datoBalanza(void) {
    unsigned char b = in(BALANZA);     // una sola lectura
    unsigned char dig = (b >= '0' && b <= '9');
    switch (estado) {
    case E_STX:    if (b == STX) estado = E_ESTADO; break;
    case E_ESTADO: est = b; n = 0; estado = E_PESO; break;
    case E_PESO:   if (!dig) { estado = E_STX; break; }
                   peso[n++] = b; if (n == 5) { n = 0; estado = E_TARA; } break;
    case E_TARA:   if (!dig) { estado = E_STX; break; }
                   tara[n++] = b; if (n == 5) estado = E_ETX; break;
    case E_ETX:    estado = E_STX;
                   if (b == ETX && (est & ERRORES) == 0) mostrar();
                   break;
    }
}
'''))
p('Si la lectura es errónea o el formato es inválido, el mensaje se descarta y el display queda como estaba (la letra solo pide actualizarlo con lecturas sin error). Como no es dedicada, toda la lógica está en la rutina y el main retorna.')
raw(box('warn', 'Erratas de la solución oficial', '<p>Al armar el número hace <code>pesoBruto = (bytesPeso[i] - \'0\'); pesoBruto = pesoBruto * 10;</code>: pisa el valor en cada vuelta (va <code>p = p*10 + dígito</code>). Usa <code>int</code>, que no alcanza para 99999. <code>encendido &lt;&lt; 7 + digito7Segmentos(d)</code> se evalúa como <code>encendido &lt;&lt; (7 + …)</code> (va <code>(encendido &lt;&lt; 7) | …</code>). Escribe en <code>PESO_LEIDO</code> (es PESO_NETO), usa <code>bytesControl</code> (declarada <code>byteControl</code>), <code>char[5] x;</code> no es C y <code>case X;</code> lleva dos puntos. El comentario dice "bits 2, 3 o 4" pero la máscara 0x0E son los bits 1, 2 y 3 (la máscara es la correcta). No apaga el display al iniciar.</p>'))

# ---------- 29 ----------
sec(29, 'Examen 13/02/2025, problema 2: cartel de LEDs carteLED (dedicada)')
raw(svg_led())
raw(table(['Dato de la letra', 'Consecuencia'], [
    ['8 filas × 128 columnas; se enciende una columna por vez', 'Cada tic se refresca una columna: COLUMNA (7 bits, solo escritura) y LEDS (byte, solo escritura).'],
    ['Caracteres de 8 × 5 + 1 columna apagada', '32 caracteres × 6 = <b>192 columnas</b> de texto.'],
    ['Corrimiento de 1 columna cada 250 ms, circular', 'Timer 400 kHz × 0,25 s = <b>100000 tics</b>: contador de 32 bits.'],
    ['Teclado: 1 interrupción por tecla, ASCII en CARACTER', 'Se juntan 32 en un buffer aparte; recién con el 32.º se reemplaza el texto.'],
    ['<code>matriz8x5[ascii][columna]</code> precargada', 'Cada elemento es el byte de LEDS de una columna del carácter.'],
], 'small'))
raw(code('''
#define N_CAR 32
#define N_COL 192                          // 32 × (5 + 1)
#define VISIBLES 128
#define TICS_250MS 100000UL                // 400 kHz × 0,25 s
unsigned char texto[N_COL];                // columnas del texto que se muestra
unsigned char nuevo[N_CAR], nNuevo = 0;    // texto que se está tecleando
unsigned char inicio = 0, col = 0;         // inicio: columna del texto en la columna 0 del cartel
unsigned long tics = 0;

void main(void) {
    unsigned char i;
    disable();
    // instalar teclado() y tiempo()
    for (i = 0; i < N_COL; i++) texto[i] = 0;
    enable();
    while (1) { }                          // dedicada
}

void interrupt teclado(void) {
    nuevo[nNuevo++] = in(CARACTER);
    if (nNuevo == N_CAR) {                 // 32 caracteres: reemplazar el texto
        unsigned char i, j, pos = 0;
        for (i = 0; i < N_CAR; i++) {
            for (j = 0; j < 5; j++) texto[pos++] = matriz8x5[nuevo[i]][j];
            texto[pos++] = 0;              // columna apagada entre caracteres
        }
        nNuevo = 0; inicio = 0; tics = 0;
    }
}

void interrupt tiempo(void) {              // 400 kHz: una columna por tic
    if (++tics == TICS_250MS) { tics = 0; inicio = (inicio + 1) % N_COL; }
    out(COLUMNA, col);
    out(LEDS, texto[(inicio + col) % N_COL]);
    col = (col + 1) % VISIBLES;
}
'''))
raw(box('warn', 'Erratas de la solución oficial', '<p><code>TICS_CAMBIO 100000</code> se compara con un <code>int</code> de 16 bits: nunca llega (va <code>unsigned long</code>). En el main usa <code>msg[pos]</code> con <code>pos</code> sin declarar (va <code>msg[i]</code>); <code>col_inicio</code> no está declarada; <code>char car</code> con signo da índices negativos para ASCII &gt; 127. La idea (buffer de 192 columnas y ventana de 128 que avanza) es la correcta.</p>'))

# ---------- 30 ----------
sec(30, 'Complemento: DMA (segundo parcial 25/11/2025, no dedicada)')
raw(table(['Puerto', 'Tipo', 'Contenido'], [
    ['DMA_E_S_INICIO, DMA_MEM_INICIO', '32 bits, solo escritura', 'dirección de E/S y de memoria donde empieza la transferencia'],
    ['DMA_CONTROL', '16 bits, solo escritura; escribirlo <b>inicia</b> la transferencia', 'bit 15 = sentido (1: E/S → memoria); bits 14..0 = cantidad de bytes'],
    ['DMA_CANT_BYTES', '16 bits, solo lectura', 'bytes transferidos desde la última interrupción'],
    ['transferencia()', 'interrupción tipo 15', 'cada 1 KB y al terminar'],
], 'small'))
raw(code('''
unsigned short faltan = 0;                 // 0 = DMA libre

void main(void) { disable(); /* instalar transferencia() en el tipo 15 */ faltan = 0; enable(); }

char programarDMA(unsigned long es, unsigned long mem, unsigned char lecturaES, unsigned short n) {
    if (faltan != 0) return 0;             // hay una transferencia en curso
    faltan = n;
    out(DMA_E_S_INICIO, es);
    out(DMA_MEM_INICIO, mem);
    out(DMA_CONTROL, ((lecturaES & 1) << 15) | (n & 0x7FFF));   // al final: arranca
    return 1;
}

void interrupt transferencia(void) {
    unsigned short t = in(DMA_CANT_BYTES);
    faltan = (t >= faltan) ? 0 : faltan - t;
}
'''))
raw(asm('''
faltan  DW 0
main    PROC
        CLI
        XOR  AX, AX
        MOV  ES, AX
        MOV  WORD PTR ES:[60], OFFSET transferencia    ; 4 × 15 = 60
        MOV  WORD PTR ES:[62], SEGMENT transferencia
        MOV  WORD PTR CS:[faltan], 0
        STI
        RET
main    ENDP
transferencia PROC FAR
        PUSH AX
        PUSH DX
        MOV  DX, DMA_CANT_BYTES
        IN   AX, DX                    ; puerto de 16 bits
        CMP  AX, CS:[faltan]
        JAE  libre
        SUB  CS:[faltan], AX
        JMP  finDMA
libre:  MOV  WORD PTR CS:[faltan], 0
finDMA: POP  DX
        POP  AX
        IRET
transferencia ENDP
'''))
raw(box('warn', 'Errata de la solución oficial', '<p>Enmascara la cantidad con <code>0xEFFF</code>, que borra el bit 12. Los 15 bits bajos son <code>0x7FFF</code>. Además, en el main usa <code>DS:[hayTransferencia]</code> y en la rutina <code>CS:</code>: conviene usar CS: en los dos.</p>'))

brk()
# ---------- 31 ----------
sec(31, 'Problema de hardware: diseñar el controlador de interrupciones')
raw(svg_ctrl_hw())
raw(table(['Examen', 'Qué piden', 'Método'], [
    ['19/12/2019, P1', 'Combinatorio: 3 fuentes, prioridad F0 &gt; F1 &gt; F2, máscara IM (IMi = 0 enmascara), salidas INTR e IA2..IA0; con 1 sola OR de 3 entradas. Luego 6 fuentes.', 'Tabla de verdad reducida y expresiones. Para 6 fuentes: controladores en cascada (daisy chaining).'],
    ['20/02/2020, P1', 'Secuencial: 2 fuentes IRQ1, IRQ0; INTR en 1 hasta INTA; IA del que llegó primero, un ciclo; si llegan juntos gana IRQ1.', 'Máquina de estados con FF D: diagrama, codificación (3 estados, 2 FF), tabla, Karnaugh, circuito.'],
], 'small'))
raw('<pre class="code">INTR = IM0·IR0 + IM1·IR1 + IM2·IR2              (la única OR de 3 entradas)\n'
    'IA0  = INTA · IM0·IR0\n'
    'IA1  = INTA · IM1·IR1 · NOT(IM0·IR0)            (no hay pedido habilitado de mayor prioridad)\n'
    'IA2  = INTA · IM2·IR2 · NOT(IM0·IR0) · NOT(IM1·IR1)</pre>')
p('Regla de la solución oficial: "una interrupción se acepta cuando hay pedido, no está enmascarada y no se pide al mismo tiempo otra de mayor prioridad no enmascarada". La forma NOT(IMj·IRj) evita usar más compuertas OR (De Morgan sobre IMj\' + IRj\'). En la versión secuencial (2020) los estados son: esperando IRQ, esperando INTA con IRQ0 primero, esperando INTA con IRQ1 primero; las salidas oficiales quedan IA1 = Q0·INTA, IA0 = Q0\'·INTA.')

# ---------- 32 ----------
sec(32, 'Las 8 preguntas del banco (Entrada/salida e interrupciones)')
raw(table(['Examen', 'Pregunta', 'Lo imprescindible', '§'], [
    ['20/02/2024 P4', 'Problema de varias INT en OR a una entrada por flanco', 'El 2.º pedido no genera flanco; si la rutina sale con él pendiente, se bloquea todo. Solución: recorrer hasta una pasada sin pedidos.', '8'],
    ['19/12/2023 P2', 'Secuencia con 8086 + controlador de interrupciones', 'IRQ → INT; fin de instrucción; apila IP, CS, FLAGS; INTA + id; vector id×4 e id×4+2; enmascara; salto far.', '11'],
    ['21/02/2022 P4', 'Cargar todo el vector desde E/S (assembler)', 'Ver abajo: CLI, ES = 0, 1024 bytes, sondeo del bit 3 de CTRL.', '12'],
    ['19/07/2019 P3', 'Comunicación CPU-controladores; arquitecturas de E/S', 'Registros del controlador; aislada (IN/OUT, Intel) vs mapeada (SPARC, RISC).', '3, 5'],
    ['21/12/2017 P1', 'Mecanismo de atención en 8086 con controlador', 'Igual que 2023 (con INTA antes de apilar).', '11'],
    ['19/03/2015 P1', 'Ídem', 'Ídem, con IF = 0.', '11'],
    ['29/07/2013 P3', 'Propósito del vector', 'Asocia identificador → dirección de la rutina; 256 × 4 bytes desde 0; entrada n en 4n.', '12'],
    ['23/12/2011 P2', 'Ciclo de interrupciones', 'Termina instrucción; salva dirección de retorno (y estado); identifica; obtiene dirección; enmascara; ejecuta la rutina.', '11'],
], 'small'))
h3('21/02/2022, pregunta 4: cargar el vector desde E/S')
p('DATA (palabra, solo lectura) entrega en orden creciente desplazamiento y segmento de cada entrada. El bit 3 de CTRL (palabra, solo lectura) indica que hay una palabra válida en DATA y se resetea al leer DATA.')
raw(asm('''
        XOR  BX, BX
        MOV  ES, BX            ; ES = 0: el vector empieza en 0000:0000
        CLI                    ; nadie puede interrumpir con el vector a medio cargar
otra:   CMP  BX, 1024          ; 256 entradas × 4 bytes
        JAE  fin
        MOV  DX, CTRL
espera: IN   AX, DX            ; sondeo
        TEST AX, 8             ; bit 3: ¿hay palabra válida?
        JZ   espera
        MOV  DX, DATA
        IN   AX, DX            ; desplazamiento o segmento, en orden
        MOV  ES:[BX], AX
        ADD  BX, 2
        JMP  otra
fin:    STI
'''))
p('La solución oficial es la misma, con un error de tipeo (<code>jz polling_ctr</code> salta a una etiqueta que se llama <code>polling_ctrl</code>).')
h3('Preguntas de los prácticos y talleres que también conviene tener listas')
raw(table(['Pregunta', 'Respuesta corta'], [
    ['¿Dónde está el vector del 8086? (P10 a)', 'En la memoria absoluta 00000h–003FFh: 256 entradas de 4 bytes (IP, CS).'],
    ['¿Cómo se instala una rutina? (P10 b)', 'CLI; ES = 0; ES:[4n] = desplazamiento; ES:[4n+2] = segmento; STI.'],
    ['¿Qué pasa si no se guarda el contexto? (P10 c, T10 c)', 'El programa interrumpido encuentra registros cambiados; en no dedicada se salva todo lo que se usa; en dedicada puede acordarse no hacerlo.'],
    ['¿Qué hacen DB y DW? (P10 d)', 'Reservan e inicializan 1 byte / 1 palabra; con DUP se repite (DB 24 DUP(0)).'],
    ['¿Por qué CS: en las rutinas? (P10 e)', 'DS es del programa interrumpido; CS lo cargó el vector y apunta al segmento de la rutina y sus variables.'],
    ['¿Qué contexto salva el 8086? ¿Qué hace IRET? (T10 a, b)', 'FLAGS, CS e IP. IRET desapila IP, CS y FLAGS.'],
    ['¿Y si llega una interrupción durante la rutina? (T10 d)', 'IF = 0: queda pendiente hasta el IRET, salvo que la rutina haga STI; ahí decide la prioridad (8259).'],
    ['Esquemas de E/S (T9 a)', 'E/S programada (sondeo), por interrupciones y DMA.'],
    ['¿Qué cambia si la máquina es dedicada? (T9 b)', '§16: dónde va la lógica, qué hace el main y qué registros se salvan.'],
], 'small'))

# ---------- 33 ----------
sec(33, 'Catálogo de los 31 problemas anteriores del banco')
raw(table(['Examen', 'Sistema', 'Tipo', 'Qué entrena'], [
    ['27/07/2024 P1', 'Portón de garaje', 'Dedicada, 10 Hz', 'Estados con motor y sentido, emergencias, esperas de N y M segundos'],
    ['19/12/2023 P2', 'Empaquetadora de caramelos', 'Dedicada, 1 kHz', 'Muestras consecutivas de un sensor, pulso por flanco, contenedores'],
    ['21/07/2023 P2', 'Robot hexápodo', 'Dedicada', 'Secuencias de motores, vueltas'],
    ['22/02/2023 P2', 'Bomba de calor de piscina', 'Dedicada, 1 Hz', 'Estados, temporizador de apagado'],
    ['22/07/2022 P2', 'Caminador Fit-Flop', 'Dedicada, 1 Hz', '§23'],
    ['22/12/2021 P1', 'Techo de invernadero', 'Dedicada, 5 Hz', 'Acumular lluvia, alarma, final de carrera'],
    ['26/07/2021 P3', 'Sierra ingletadora', 'Dedicada, 100 Hz', 'Seguridad + instalación en 8086'],
    ['27/03/2021 P3', 'Frenos ABS', '10 kHz', 'Medir velocidad de giro de dos ruedas'],
    ['02/2021 Ej. 5', 'Algas en piscina', 'Dedicada, 10 ms', 'Dosificación por umbral'],
    ['28/07/2020 P2', 'COVIDFREE (aforo)', 'Dedicada, 10 Hz', 'Contadores, pantallas, alarmas'],
    ['20/02/2020 P2', 'Compuertas de represa', '10 Hz', 'Motor con cambio de sentido, espera de 5 min'],
    ['20/02/2020 P1', 'Controlador de interrupciones', 'Hardware secuencial', '§31'],
    ['19/12/2019 P1', 'Controlador de interrupciones', 'Hardware combinatorio', '§31'],
    ['19/07/2019 P1', 'Clasificador de paquetes', 'Dedicada, 1 kHz', 'Cinta con estaciones, timeouts'],
    ['14/02/2019 P1', 'Patineta eléctrica', 'Dedicada, 1 kHz', 'Velocímetro por tics, límites en tics'],
    ['20/12/2018 P1', 'Expendedora de café', 'Dedicada, 10 Hz', 'Fichas, válvulas por tiempo (como SnackArk)'],
    ['20/07/2018 P1', 'Radar de tránsito', 'Dedicada, 10 Hz', 'Puertos de 16 bits, infracciones'],
    ['15/02/2018 P1', 'Cajas de supermercado', 'Dedicada, 10 Hz', 'Códigos, peso, funciones auxiliares'],
    ['21/07/2017 P1', 'Llave termo-magnética', 'Dedicada, 100 kHz', 'Curva por tramos, medir 1 ms después'],
    ['22/07/2016 P1', 'Contador digital (Medi2)', 'Dedicada, 64 Hz', 'Display de 4 dígitos, promedio de medidas'],
    ['22/02/2016 P1', 'Bomba solar de piscina', 'Dedicada, 10 Hz', 'Cebado, caudal'],
    ['23/12/2015 P1', 'Consumo de agua', 'Dedicado, 5 Hz', 'Acumular en centilitros, palabras de 16 bits'],
    ['24/07/2015 P1', 'Guardabultos', 'Dedicado, 50 Hz', 'Tickets, casilleros'],
    ['23/12/2014 P1', 'Cuadricóptero SantaCóptero', '<b>No dedicada</b>, 20 Hz', 'Campos de 4 y 2 bits en puertos de 16 y 8 bits, 500 ms ignorando golpes'],
    ['26/07/2014 P2', 'Batería electrónica Bitbeat', 'Dedicada, 4 Hz', 'Pads por interrupción, C + compilar a 8086'],
    ['19/02/2014 P1', 'Escalera mecánica', '—', 'Diagrama de estados + sondeo de sensores'],
    ['23/12/2013 P1', 'Medidor láser (LRF) en un motor', '—', 'getDistances() + compilar a 8086'],
    ['22/02/2013 P1', 'Sonar', 'TIMER_FREC a elegir', 'Elegir la frecuencia; compilar con pasaje por stack'],
    ['22/12/2012 P1', 'Luces navideñas por oficina', '—', 'Puerto de 16 bits (oficina | color); función en 8086 con parámetros en registros'],
    ['23/07/2012 P2', 'Tragamonedas de 3 ruedas', '—', 'Estados, ruedas que se detienen en secuencia'],
    ['17/02/2012 P2', 'Sillón de avión', 'Dedicada', 'Motores hasta una posición'],
], 'small'))
p('Fuente: <i>Banco de preguntas y problemas de exámenes</i>, Parte 2, "Sistemas con 8086: E/S e interrupciones" (págs. 124 en adelante), con letra y solución oficial de cada uno. Todos salen con la receta de §18: puertos, eventos, ¿dedicada?, estados, tics, salidas.')

# ---------- 34 ----------
sec(34, 'Errores frecuentes y lista de control')
raw(table(['Error', 'Corrección'], [
    ['Leer dos veces un puerto que se borra al leer', 'Leer una vez y guardar.'],
    ['Leer un puerto de solo escritura (o uno L/E independiente)', 'Copia en variable o byte completo.'],
    ['Escribir el byte completo en un puerto L/E normal', 'Leer, enmascarar, escribir.'],
    ['<code>char</code> con signo para bytes de puertos', '<code>unsigned char</code>.'],
    ['Contadores de 16 bits para 100000 o 144000 tics; <code>int</code> para 99999', '<code>unsigned long</code>.'],
    ['Dividir antes de multiplicar (<code>v * (d / 30)</code>)', '<code>v * d / 30</code>.'],
    ['<code>=</code> en vez de <code>==</code>; precedencia de <code>&amp;</code> y <code>&lt;&lt;</code>', 'Paréntesis siempre.'],
    ['<code>while (1)</code> en máquina no dedicada', 'El main retorna; la lógica va en las rutinas.'],
    ['RET en una rutina de interrupción', 'IRET.'],
    ['No salvar AX/BX/DX; PUSH AL', 'PUSH AX… y POP en orden inverso.'],
    ['DS: para variables de la rutina', 'CS:.'],
    ['Instalar sin CLI; CS antes que IP', 'CLI; IP en 4n; CS en 4n+2; STI.'],
    ['OR cableado por flanco: atender uno (o todos una vez) y salir', 'Repetir el recorrido hasta una pasada sin pedidos.'],
], 'small'))
raw(table(['Tengo que poder…', '✓'], [
    ['Explicar buses (simple / inteligente, arbitraje) y registros del controlador con sus 4 tipos de acceso.', '☐'],
    ['Comparar E/S aislada y mapeada; sondeo, interrupciones y DMA.', '☐'],
    ['Explicar nivel y flanco, el problema del OR cableado y su solución.', '☐'],
    ['Describir líneas independientes, daisy chain, 8259 e identificación por software.', '☐'],
    ['Distinguir enmascaramiento (IF) de deshabilitación (MASK_INT); prioridades.', '☐'],
    ['Escribir en orden el ciclo de atención del 8086.', '☐'],
    ['Calcular 4n, instalar una rutina y elegir CS:IP para una dirección física.', '☐'],
    ['Dibujar el stack y explicar IRET frente a RET.', '☐'],
    ['Decidir dedicada / no dedicada y escribir el main correcto.', '☐'],
    ['Pasar plazos a tics y elegir el tipo del contador.', '☐'],
    ['Compilar a 8086 una rutina con arreglos, loops y puertos.', '☐'],
    ['Resolver crucero, receptor, SnackArk, balanza y cartel sin mirar.', '☐'],
], 'small'))

# ---------- 35 ----------
sec(35, 'Fuentes')
raw(table(['Fuente', 'Uso'], [
    ['Notas de Teórico 15, Entrada/Salida (v4.4, 2026) y 16, Interrupciones (2026), en <code>Material_Curso/Temario/12_Entrada_Salida_e_Interrupciones/</code>', 'Toda la teoría (§2–§16).'],
    ['Práctico 9 (letra 2023), Práctico 10, Taller 9, Taller 10 y presentación del Práctico 9 (2026)', 'Bomba, Fit-Flop, gas, instalaciones, preguntas, dedicada / no dedicada.'],
    ['Banco de preguntas y problemas de exámenes (14/12/2026): págs. 75–77 (preguntas), 92–104 (problemas desde dic/2024), 124 en adelante (anteriores)', 'Preguntas, letras y soluciones oficiales.'],
    ['Soluciones oficiales: <code>solExAC202507.pdf</code> (byte Estado de la balanza), <code>solSegundoParcialAC2025.pdf</code> (DMA)', 'Datos que el banco no transcribe y erratas.'],
    ['OpenFING 2022, clases 16 (E/S), 17 y 18 (Interrupciones I y II)', 'Explicación oral.'],
    ['Intel 8086 Family User\'s Manual (1979)', 'Orden INTA → apilar, TF; complemento, no reemplaza a la Nota.'],
], 'small'))
raw(box('note', 'Criterio', '<p>Cuando una solución oficial tiene erratas, se muestra la versión corregida y se listan las erratas. Las resoluciones de estudiantes (carpeta no oficial) se usan solo como alerta.</p>'))
