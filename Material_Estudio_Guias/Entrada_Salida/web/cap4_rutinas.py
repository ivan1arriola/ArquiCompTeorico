# Partes V y VI: rutinas de interrupción en C y 8086 (caps. 33 a 46)
parte('V', 'Rutinas de interrupción', 'Cómo se escribe una rutina en C y en 8086, cómo se instala en el vector, qué guarda el hardware en la pila y por qué se termina con IRET. Todo con el simulador de pila.')

# ---------- 33 ----------
cap(33, 'Rutina de interrupción y función común')
raw(table(['', 'Función (procedimiento)', 'Rutina de interrupción (ISR)'], [
    ['Quién la llama', 'El programa, con <code>CALL</code>, cuando quiere', 'El hardware, entre dos instrucciones cualesquiera'],
    ['Parámetros', 'Sí (por pila o registros)', '<b>No</b>: nadie se los puede pasar. Se comunica con variables globales y puertos'],
    ['Valor de retorno', 'Puede devolver (en AX)', '<b>No</b>: no hay quién lo reciba'],
    ['Qué apila la llamada', 'IP (CALL cercano) o IP y CS (lejano)', 'FLAGS, CS e IP'],
    ['Retorno', '<code>RET</code> / <code>RETF</code>', '<code>IRET</code>'],
    ['Registros', 'Según la convención del compilador', 'Debe salvar <b>todos</b> los que modifica'],
    ['En C del curso', '<code>void f(void)</code>', '<code>void interrupt f(void)</code>'],
]))

# ---------- 34 ----------
cap(34, 'void interrupt en C')
raw(code('''
unsigned short tics = 0;          // global: la comparten la rutina y el resto del programa

void interrupt tiempo(void) {     // "interrupt": el compilador la termina con IRET y salva registros
    tics++;                       // sin parámetros ni return: todo por variables globales
}
'''))
p('<code>interrupt</code> no es C estándar: es una extensión de los compiladores de 8086 que usa el curso. Le indica al compilador tres cosas: salvar al entrar los registros que use, restaurarlos al salir y terminar con <code>IRET</code>. La rutina no se llama desde ningún lado: se instala su dirección en el vector y la invoca el hardware.')

# ---------- 35 ----------
cap(35, 'PROC FAR, ENDP, NEAR y FAR; RET, RETF e IRET')
raw(code('''
tiempo  PROC FAR          ; empieza el procedimiento "tiempo"; FAR = se llega con CS e IP
        INC WORD PTR CS:[tics]
        IRET              ; saca IP, CS y FLAGS
tiempo  ENDP              ; termina el procedimiento (directiva: no genera código)
''', 'asm'))
raw(table(['Concepto', 'NEAR (cercano)', 'FAR (lejano)'], [
    ['Destino', 'mismo segmento de código (solo cambia IP)', 'cualquier segmento (cambian CS e IP)'],
    ['CALL apila', 'IP (2 bytes)', 'CS y después IP (4 bytes)'],
    ['Retorno', '<code>RET</code>: saca IP', '<code>RETF</code>: saca IP y CS'],
]))
raw(table(['Retorno', 'Saca', 'SP aumenta', 'Para'], [
    ['<code>RET</code>', 'IP', '2', 'procedimiento NEAR'],
    ['<code>RETF</code>', 'IP, CS', '4', 'procedimiento FAR'],
    ['<code>IRET</code>', 'IP, CS, FLAGS', '6', 'rutina de interrupción'],
], 'small'))
p('Una rutina de interrupción se declara <code>PROC FAR</code> porque el vector tiene CS e IP: la CPU llega a ella con un salto lejano. Pero el FAR no basta: hay que terminar con <code>IRET</code> porque además de CS:IP se apiló FLAGS.')

# ---------- 36 ----------
cap(36, 'XOR AX, AX y MOV ES, AX: apuntar al vector')
raw(table(['Instrucción', 'Qué hace', 'Por qué así'], [
    ['<code>XOR AX, AX</code>', 'AX = AX XOR AX = 0 (todo bit XOR sí mismo da 0). Pone ZF = 1, CF = 0.', 'Forma corta y clásica de poner un registro en 0 (equivale a <code>MOV AX, 0</code>)'],
    ['<code>MOV ES, AX</code>', 'ES = 0000h', 'El 8086 <b>no permite</b> <code>MOV ES, 0</code>: un registro de segmento solo se carga desde un registro general o memoria'],
]))
p('Con ES = 0000h, <code>ES:[24h]</code> es la dirección física 0000h × 16 + 24h = 00024h: la entrada del tipo 9 en el vector, que vive en 00000h…003FFh.')
chunk(12)

# ---------- 37 ----------
cap(37, 'Instalar una rutina en el vector, línea por línea')
widget('vector')
p('Ejemplo del Práctico 10, ej. 3: tipo 9, rutina en la dirección física 3340Ah. 4 × 9 = 36 = 24h, así que IP va en 0000:0024h y CS en 0000:0026h. Ejecutalo paso a paso y mirá cómo cambia la memoria (los bytes quedan en little endian):')
widget('stack', esc='instalar')
raw(table(['Línea', 'Qué hace', 'Memoria 00024h…00027h después'], [
    ['<code>CLI</code>', 'IF = 0: ninguna interrupción puede usar la entrada a medio escribir', '?? ?? ?? ??'],
    ['<code>XOR AX, AX</code>', 'AX = 0', '?? ?? ?? ??'],
    ['<code>MOV ES, AX</code>', 'ES = 0', '?? ?? ?? ??'],
    ['<code>MOV WORD PTR ES:[24h], 000Ah</code>', 'IP de la rutina', '0A 00 ?? ??'],
    ['<code>MOV WORD PTR ES:[26h], 3340h</code>', 'CS de la rutina', '0A 00 40 33'],
    ['<code>STI</code>', 'IF = 1', '0A 00 40 33'],
], 'small'))
chunk(13)

# ---------- 38 ----------
cap(38, 'Qué guarda el hardware: la interrupción completa en el simulador')
p('Situación: el programa está en CS:IP = 1000h:01FDh, la pila en SS:SP = 3000h:1000h, FLAGS = 0202h (IF = 1). Llega la interrupción del tipo 9 (la rutina está en 3340h:000Ah según el vector cargado en el capítulo anterior). La línea ⚡ es lo que hace el hardware, sin instrucciones.')
widget('stack', esc='interrupcion')
traza(['Momento', 'SP', 'Pila (de la dirección mayor a la menor)', 'CS:IP', 'IF'], [
    ['antes', '1000h', '(vacía)', '1000:01FD (instrucción que se ejecuta)', '1'],
    ['termina la instrucción', '1000h', '', '1000:0200 (próxima)', '1'],
    ['apila FLAGS', '0FFEh', '[0FFEh] = 0202h', '', '1'],
    ['IF = 0, TF = 0', '0FFEh', '', '', '<b>0</b>'],
    ['apila CS', '0FFCh', '[0FFCh] = 1000h', '', '0'],
    ['apila IP', '0FFAh', '[0FFAh] = 0200h', '', '0'],
    ['lee el vector', '0FFAh', '', '<b>3340:000A</b>', '0'],
    ['rutina: PUSH AX…POP AX', 'vuelve a 0FFAh', '', '', '0'],
    ['IRET', '<b>1000h</b>', 'saca IP = 0200h, CS = 1000h, FLAGS = 0202h', '1000:0200', '<b>1</b>'],
])
chunk(14)

# ---------- 39 ----------
cap(39, 'Preservar los registros')
raw(code('''
teclado PROC FAR
        PUSH AX          ; la rutina va a usar AX y DX: salvarlos primero
        PUSH DX
        MOV DX, 60h
        IN  AL, DX       ; cambia AL (parte de AX)
        MOV CS:[ultima], AL
        POP DX           ; restaurar en ORDEN INVERSO (la pila es LIFO)
        POP AX
        IRET
teclado ENDP
''', 'asm'))
p('Si los POP se hacen en el mismo orden que los PUSH, los registros quedan intercambiados. Miralo:')
widget('stack', esc='poporden')
raw(box('warn', 'Sin PUSH AL', '<p>La pila del 8086 trabaja con palabras: no existe <code>PUSH AL</code>. Si la rutina toca AL, se salva AX.</p>'))

# ---------- 40 ----------
cap(40, 'IRET a fondo, y qué pasa con RET o RETF')
raw(table(['IRET hace, en orden', 'SP'], [
    ['IP = [SS:SP]', '+2'],
    ['CS = [SS:SP]', '+2'],
    ['FLAGS = [SS:SP]', '+2'],
], 'small'))
p('Es el orden inverso de la entrada (FLAGS, CS, IP). Como restaura FLAGS, también restaura <b>IF = 1</b>: por eso la rutina no necesita <code>STI</code> ni <code>POPF</code> al final. Y como IF vuelve en el mismo instante en que se retorna, no hay hueco para que una interrupción nueva caiga en medio del retorno.')
h3('Error: terminar con RET')
widget('stack', esc='retmal')
p('RET saca solo IP (0200h). Quedan CS de la rutina (3340h) y FLAGS en la pila: la CPU sigue en 3340h:0200h, una dirección arbitraria dentro del segmento de la rutina, con la pila corrida 4 bytes. IF sigue en 0: nunca más se atiende una interrupción.')
h3('Error: terminar con RETF')
widget('stack', esc='retfmal')
p('RETF vuelve a la dirección correcta (1000h:0200h), pero deja FLAGS en la pila (SP corrido 2 bytes: el próximo POP del programa saca 0202h) y no restaura IF, que queda en 0.')

# ---------- 41 ----------
cap(41, 'El ciclo completo, de punta a punta')
raw(table(['#', 'Quién', 'Qué pasa', 'Estado'], [
    ['1', 'main', '<code>CLI</code>, instala el vector (cap. 37), inicializa, <code>STI</code>', 'IF = 1'],
    ['2', 'controlador', 'ocurre el evento: pone su bit de pedido y su salida INT (si MASK_INT = 1)', 'IRQ = 1'],
    ['3', '8259', 'pide a la CPU por INTR', 'INTR = 1'],
    ['4', 'CPU', 'termina la instrucción en curso; como IF = 1, acepta', ''],
    ['5', 'CPU / 8259', 'INTA; el 8259 pone el tipo n en el bus de datos', 'n = 9'],
    ['6', 'CPU', 'apila FLAGS, IF = TF = 0, apila CS e IP', 'SP −6'],
    ['7', 'CPU', 'IP = [4n], CS = [4n+2]', 'salto lejano'],
    ['8', 'rutina', 'salva registros, lee el puerto (el controlador baja el pedido), actualiza variables, restaura', ''],
    ['9', 'rutina', '<code>IRET</code>', 'SP +6, IF = 1'],
    ['10', 'main', 'sigue en la instrucción siguiente, sin enterarse', ''],
], 'small'))
widget('ciclo')

# =====================================================================
parte('VI', 'Temas de la Nota 16 y traducción a 8086', 'Nivel y flanco, varios controladores en una línea, prioridades e interrupción de interrupción, variables con CS:, traducción de C a 8086 y máquinas dedicadas y no dedicadas.')

# ---------- 42 ----------
cap(42, 'Nivel, flanco, OR cableado, flip-flop y multiplexor')
p('Cuando varios controladores comparten una sola línea INT, la línea es el OR de todos los pedidos. El simulador compara tres rutinas posibles con pedidos por flanco: atender uno y salir, atender todos una vez y salir, y repetir el recorrido hasta una pasada sin pedidos (la correcta según la Nota 16).')
widget('orc')
chunk(8)

# ---------- 43 ----------
cap(43, 'Identificación, prioridades, NMI e interrupción de interrupción')
raw(table(['Tema', 'Qué tenés que saber'], [
    ['Identificar', 'Cuatro mecanismos: líneas independientes, daisy chain INT/INTA, controlador (8259), software (cap. 32).'],
    ['Prioridad fija', 'Siempre gana el mismo (por ejemplo IRQ0 sobre IRQ7).'],
    ['Prioridad configurable', 'El software decide el orden (8259 programable).'],
    ['Sin prioridad', 'Equitativa: round-robin, el último atendido pasa al final.'],
    ['NMI', 'Tipo 2 en el 8086, entrada aparte, ignora IF. CLI no la afecta.'],
    ['Interrupción de interrupción', 'Solo si la rutina ejecuta <code>STI</code>. El 8259 lleva en su registro <b>ISR</b> (In Service Register) qué niveles están en atención y solo deja pasar uno de mayor prioridad. No confundir con ISR = Interrupt Service Routine (la rutina).'],
    ['Regla de nivel', 'Con una interrupción en servicio solo se acepta otra de nivel <b>igual o superior</b> (en algunas arquitecturas, solo estrictamente superior). La CPU o el controlador guardan el «nivel actual de interrupción» y lo actualizan al invocar la rutina (Nota 16, 16.8).'],
    ['Sondeo con interrupciones', 'Dos formas de sondear un controlador que no interrumpe. Con un <b>timer</b>: la reacción tiene retardo, de hasta un período del timer. En el <b>main</b>: la reacción es instantánea (por eso en máquinas dedicadas el sondeo va en el main).'],
    ['Fin de interrupción', 'Con 8259 la rutina avisa el fin (EOI) para que el ISR libere ese nivel. En los problemas del curso no se pide.'],
], 'small'))

# ---------- 44 ----------
cap(44, 'Variables de la rutina: CS:, DB, DW y DUP')
raw(table(['Directiva', 'Reserva', 'Equivale en C'], [
    ['<code>x DB 0</code>', '1 byte con 0', '<code>unsigned char x = 0;</code>'],
    ['<code>t DW 0</code>', '1 palabra (2 bytes) con 0', '<code>unsigned short t = 0;</code>'],
    ['<code>n DD 0</code>', '2 palabras (4 bytes)', '<code>unsigned long n = 0;</code> (se opera en dos mitades)'],
    ['<code>v DB 16 DUP(0)</code>', '16 bytes con 0', '<code>unsigned char v[16] = {0};</code>'],
    ['<code>w DW 8 DUP(?)</code>', '8 palabras sin inicializar', '<code>unsigned short w[8];</code>'],
], 'small'))
chunk(15)

# ---------- 45 ----------
cap(45, 'Traducir C a 8086')
chunk(17)
chunk(20)
h3('Saltos con y sin signo')
raw(table(['Condición en C', 'Sin signo (unsigned)', 'Con signo'], [
    ['a == b', '<code>JE</code> (= <code>JZ</code>)', '<code>JE</code>'],
    ['a != b', '<code>JNE</code>', '<code>JNE</code>'],
    ['a &lt; b', '<code>JB</code>', '<code>JL</code>'],
    ['a &lt;= b', '<code>JBE</code>', '<code>JLE</code>'],
    ['a &gt; b', '<code>JA</code>', '<code>JG</code>'],
    ['a &gt;= b', '<code>JAE</code>', '<code>JGE</code>'],
], 'small'))
h3('Contador de 32 bits en 8086')
raw(code('''
; tics++ con tics DD (32 bits): parte baja en CS:[tics], alta en CS:[tics+2]
ADD WORD PTR CS:[tics], 1      ; suma 1 a la parte baja; CF = 1 si pasó de FFFFh a 0000h
ADC WORD PTR CS:[tics+2], 0    ; suma el acarreo a la parte alta
; (INC no sirve para la parte baja: no actualiza CF)
''', 'asm'))
chunk(21)

# ---------- 46 ----------
cap(46, 'Máquina dedicada y no dedicada')
chunk(16)
